# Quantum Science RAG Chatbot

A beginner-friendly Retrieval-Augmented Generation (RAG) chatbot that helps users understand quantum science and quantum computing through simple, context-based explanations.

The chatbot retrieves relevant information from selected research papers and uses a Large Language Model (LLM) to generate understandable answers grounded in the retrieved documents.

## 1. Project Overview

Understanding quantum science can be challenging for beginners because research papers often contain complex terminology and mathematical concepts.

This project addresses that problem by providing a conversational interface where users can ask questions about quantum science and receive beginner-friendly explanations based on a curated knowledge base.

### Key Features

- PDF document ingestion and text extraction.
- Text chunking for efficient document retrieval.
- Semantic embedding generation.
- Vector storage and similarity-based retrieval.
- Context-aware answer generation using an LLM.
- Source information and citations.
- RAG evaluation using RAGAS.

## 2. Technology Stack

| Component            | Technology                                    |
| -------------------- | --------------------------------------------- |
| Programming language | Python                                        |
| LLM                  | Groq API – GPT-OSS-20B                        |
| Embedding model      | Sentence Transformers – all-MiniLM-L6-v2      |
| Vector database      | Weaviate Cloud                                |
| Vector indexing      | HNSW                                          |
| Similarity metric    | Cosine similarity                             |
| RAG framework        | LangChain                                     |
| Evaluation           | RAGAS                                         |
| Interface            | Gradio (if included in the final application) |

## 3. System Architecture

The application follows a Retrieval-Augmented Generation architecture with two main workflows: document ingestion and question answering.

### Architecture Diagram

```mermaid
flowchart TD
    A[Research Papers - PDF] --> B[Document Loader]
    B --> C[Text Splitter]
    C --> D[Embedding Model]
    D --> E[Weaviate Vector Database]

    F[User Question] --> G[Embedding Model]
    G --> H[RAG Retriever]
    E --> H
    H --> I[Relevant Context]
    I --> J[LLM - Groq GPT-OSS-20B]
    J --> K[Generated Answer]
    K --> L[User Interface]
```

### Workflow Explanation

**Document Ingestion**

1. Research papers are loaded from PDF files.
2. Extracted text is divided into smaller chunks.
3. The embedding model converts chunks into numerical vectors.
4. Vectors and associated metadata are stored in Weaviate Cloud.

**Question Answering**

1. The user submits a question.
2. The question is converted into an embedding.
3. The retriever searches Weaviate for semantically relevant chunks.
4. Retrieved context is passed to the LLM.
5. Groq generates an answer using the retrieved information.
6. The answer and available source information are returned to the user.

## 4. Project Setup

### Prerequisites

- Python 3.14.7
- Git
- Weaviate Cloud account
- Groq API key

### Clone the Repository

```bash
git clone https://github.com/shiv-1024/Quantum-Science-RAG-Chatbot.git
cd Quantum-Science-RAG-Chatbot
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Environment Configuration

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GROQ_API_KEY=your_groq_api_key
WEAVIATE_URL=your_weaviate_cluster_url
WEAVIATE_API_KEY=your_weaviate_api_key
```

Replace the placeholder values with your actual credentials.

**Security:** Never upload your `.env` file or expose API keys in the GitHub repository.

## 6. Running the Application

After configuring the environment variables and installing dependencies:

1. Verify that your Weaviate Cloud database is accessible.
2. Confirm that the required collection and document vectors are available.
3. Start the application using its main entry-point file.

For example, if your entry-point is `app.py`:

```bash
python app.py
```

If your project uses a different entry point, replace the command with the appropriate filename.

## 7. RAG Evaluation

The chatbot is evaluated using RAGAS to assess the quality of its generated responses.

The evaluation uses a question-and-answer dataset containing user questions, retrieved contexts, generated responses, and reference answers.

### Evaluation Metrics

| Metric           | Purpose                                                               |
| ---------------- | --------------------------------------------------------------------- |
| Faithfulness     | Measures whether generated claims are supported by retrieved context. |
| Answer Relevancy | Measures how relevant the generated answer is to the user's question. |

### Evaluation Results

The initial evaluation produced the following scores:

| Metric           |  Score |
| ---------------- | -----: |
| Faithfulness     | 0.5733 |
| Answer Relevancy | 0.7733 |

These results provide an initial measurement of the chatbot's grounding and answer relevance on the evaluated subset.

## 8. Knowledge Base

The initial knowledge base includes the following research papers:

1. Richard P. Feynman (1982) – *Simulating Physics with Computers*.
2. Peter W. Shor (1994) – *Algorithms for Quantum Computation: Discrete Logarithms and Factoring*.
3. Lov K. Grover (1996) – *A Fast Quantum Mechanical Algorithm for Database Search*.

These papers provide foundational material on quantum computation, quantum algorithms, and quantum search.

## 9. Limitations

- Responses depend on the information available in the knowledge base.
- The chatbot may not answer questions outside its document collection accurately.
- Retrieval quality depends on document chunking and embedding similarity.
- Generated answers may occasionally contain unsupported information.
- RAGAS evaluation scores depend on the evaluation dataset and evaluator model.

## 10. Future Improvements

- Expand the knowledge base with additional quantum science resources.
- Improve retrieval quality through chunking and retrieval optimization.
- Add conversation history for multi-turn interactions.
- Improve source attribution and citation accuracy.
- Expand evaluation using a larger and more diverse question dataset.

## 11. Conclusion

The Quantum Science RAG Chatbot demonstrates how Retrieval-Augmented Generation can make complex scientific information more accessible to beginners.

By combining semantic retrieval, a vector database, and an LLM, the application provides a conversational way to explore foundational concepts in quantum science.
