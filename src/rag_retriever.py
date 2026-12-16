from src.weaviate_manager import WeaviateManager
from src.embedding_manager import EmbeddingManager


class RagRetriever:
    def __init__(self, database: WeaviateManager, embedding_manager: EmbeddingManager):
        self.database = database
        self.embedding_manager = embedding_manager

    def retrieve(self, query: str, top_k: int = 5, score_threshold: float = 0.0):
        query_embeddings = self.embedding_manager.generate_embedding([query])[0]

        try:
            collection = self.database.client.collections.get('Quantum_Science')

            result = collection.query.near_vector(
                near_vector=query_embeddings.tolist(),
                limit=top_k,
                return_metadata=['distance']
            )

            retrieved_docs = []

            if result.objects:

                for i, obj in enumerate(result.objects):

                    distance = obj.metadata.distance
                    similarity_score = 1 - distance

                    if similarity_score >= score_threshold:
                        retrieved_docs.append(
                            {
                                'id': obj.uuid,
                                'content': obj.properties['content'],
                                "metadata": {
                                    "source_file": obj.properties.get("source_file"),
                                    "page": obj.properties.get("page"),
                                    "file_type": obj.properties.get("file_type")
                                },
                                "distance": distance,
                                "similarity_score": similarity_score,
                                "rank": i + 1
                            }
                        )

                print(
                    f"Retrieved {len(retrieved_docs)} documents "
                    f"(after filtering)"
                )

            else:
                print("No documents found")

            return retrieved_docs

        except Exception as e:
            print(f"Error during retrieval: {e}")
            return []