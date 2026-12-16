import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

groq_api_key = os.getenv('GROQ_API_KEY')

llm = ChatGroq(api_key=groq_api_key,model='openai/gpt-oss-20b',temperature=0.1,max_tokens=1024)

class RAGpipeline:

    def __init__(self, retriever, llm):
        self.retriever = retriever
        self.llm = llm
        self.history = []

    def query(self, question: str, top_k: int = 5,
              min_score: float = 0.2, stream: bool = False,
              summarize: bool = False):

        results = self.retriever.retrieve(
            question, top_k=top_k, score_threshold=min_score
        )

        history_context = ""

        if self.history:
            recent_history = self.history[-4:]

            history_context = "\n".join(
                [
                    f"User: {item['question']}\nAssistant: {item['answer']}"
                    for item in recent_history
                ]
            )

        if not results:
            answer = "No relevant context found in the knowledge base."
            sources = []
            context = ""

        else:
            context = '\n\n'.join([doc['content'] for doc in results])

            sources = [
                {
                    "source": doc["metadata"].get("source_file", "unknown"),
                    "page": doc["metadata"].get("page", "unknown"),
                    "score": doc["similarity_score"],
                    "preview": doc["content"][:200]
                }
                for doc in results
            ]

            prompt = f"""
You are a beginner-friendly quantum science assistant.
Your audience has little or no knowledge of quantum physics.

Use the previous conversation only to understand follow-up questions.
Your answers must still be supported by the retrieved context.
If the retrieved context does not support an answer, say so.

Follow these rules strictly:
1. Answer using ONLY the information provided in the context.
2. Do not use your pretrained knowledge or outside information.
3. If the context does not contain enough information to answer,
   respond with:
   "I couldn't find enough information about this topic
   in my knowledge base."
4. Explain scientific and technical terms in simple language.
5. Keep your answers clear, accurate, and beginner-friendly.
6. Do not invent facts, explanations, or references.

Previous conversation:
{history_context}

Context:
{context}

Question:
{question}

Answer:
"""

            if stream:
                answer_parts = []

                for chunk in self.llm.stream(prompt):
                    text = chunk.content

                    if text:
                        print(text, end='', flush=True)
                        answer_parts.append(text)

                print()
                answer = "".join(answer_parts)

            else:
                response = self.llm.invoke([prompt])
                answer = response.content

        summary = None

        if summarize and sources:
            summary_prompt = f"""
You are a quantum science research paper summarization assistant.

Your task is to summarize the information in the provided context.

STRICT RULES:
1. Use ONLY the information in the context.
2. Do not use pretrained knowledge or outside information.
3. Do not invent findings, methods, or conclusions.
4. Organize the summary by research paper.
5. If the context does not contain enough information
   about a paper, explicitly mention that limitation.
6. Explain technical concepts clearly.

Context:
{context}

Task:
Summarize the main ideas contained in the retrieved
passages. Identify the research paper using its source
filename. Do not claim this is a complete summary of
a paper unless the context supports that claim.

Summary:
"""
            summary_response = self.llm.invoke([summary_prompt])
            summary = summary_response.content

        citations = [
            f"[{i+1}] {src['source']} (page: {src['page']})"
            for i, src in enumerate(sources)
        ]

        answer_with_citations = (
            answer + "\n\nCitations:\n" + "\n".join(citations)
            if citations else answer
        )

        self.history.append({
            "question": question,
            "answer": answer,
            "sources": sources,
            "summary": summary
        })

        return {
            "question": question,
            "answer": answer_with_citations,
            "sources": sources,
            "summary": summary,
            "history": self.history
        }