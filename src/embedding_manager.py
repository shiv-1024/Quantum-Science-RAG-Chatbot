from sentence_transformers import SentenceTransformer
from typing import List


class EmbeddingManager:
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model_name = model_name
        self.model = None
        self._load_model()

    def _load_model(self):
        print(f'Loading embedding Model:{self.model_name}')

        self.model = SentenceTransformer(self.model_name)

        print(f'Model Loaded Sucessfully. Embedding Dimension : {self.model.get_embedding_dimension()}')

    def generate_embedding(self, texts: List[str]):
        if self.model is None:
            raise ValueError('Model Not Found')

        print(f'Generate Embeddings for {len(texts)} texts...')

        embeddings = self.model.encode(
            texts,
            show_progress_bar=True,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        print(f'Generate embeddings with shape:{embeddings.shape}')

        return embeddings