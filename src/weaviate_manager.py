import os
import weaviate
from dotenv import load_dotenv
from weaviate.classes.init import Auth
from weaviate.classes.config import Configure, VectorDistances

load_dotenv()


class WeaviateManager:
    def __init__(self):
        self.client = None
        self._connect()

    def _connect(self):

        print(f'Connecting To Weaviate Cloud....')

        self.client = weaviate.connect_to_weaviate_cloud(
            os.getenv('WEAVIATE_URL'),
            auth_credentials=Auth.api_key(
                os.getenv('WEAVIATE_API_KEY')
            )
        )

        if self.client.is_ready():
            print('Connected Sucessfully')

    def create_collection(self, collection_name: str = 'Quantum_Science'):

        if self.client.collections.exists(collection_name):
            print(f'Collection {collection_name} already exists')
            return self.client.collections.get(collection_name)

        collection = self.client.collections.create(
            name=collection_name,
            vector_config=Configure.Vectors.self_provided(
                vector_index_config=Configure.VectorIndex.hfresh(
                    distance_metric=VectorDistances.COSINE
                )
            )
        )

        print(f'Collection {collection_name} created successfully')

        return collection

    def insert_documents(self, chunks, embeddings):

        if len(chunks) != len(embeddings):
            raise ValueError('Chunks and embeddings count do not match')

        collection = self.client.collections.get('Quantum_Science')

        with collection.batch.dynamic() as batch:

            for chunk, embedding in zip(chunks, embeddings):

                batch.add_object(
                    properties={
                        'content': chunk.page_content,
                        'source_file': chunk.metadata.get('source_file', 'unknown'),
                        'page': chunk.metadata.get('page', -1),
                        'file_type': chunk.metadata.get('file_type', 'unknown')
                    },
                    vector=embedding.tolist()
                )

        print(f'Successfully Inserted {len(chunks)} chunks!')

    def close(self):
        if self.client is not None:
            self.client.close()
            print("Weaviate connection closed.")