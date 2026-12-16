from src.embedding_manager import EmbeddingManager
from src.weaviate_manager import WeaviateManager
from src.rag_retriever import RagRetriever
from src.rag_pipeline import RAGpipeline, llm


def initialize_chatbot():


    embedding_manager = EmbeddingManager()


    database = WeaviateManager()

    retriever = RagRetriever(
        database=database,
        embedding_manager=embedding_manager
    )

    chat = RAGpipeline(
        retriever=retriever,
        llm=llm
    )

    return chat


if __name__ == "__main__":

    chat = initialize_chatbot()

    try:
        while True:

            question = input("\nYou: ")

            if question.lower() in ["exit", "quit"]:
                break

            response = chat.query(question)

            print("\nAssistant:")
            print(response["answer"])

    finally:
        chat.retriever.database.client.close()
        print("\nWeaviate connection closed.")