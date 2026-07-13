from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    def __init__(self, model_name: str, device: str = "cuda"):
        self.model = SentenceTransformer(model_name, device=device)
        self.device = device
        self.embedding_dim = self.model.get_sentence_embedding_dimension()

    def encode(self, texts, batch_size: int = 32, show_progress: bool = False):
        return self.model.encode(
            texts,
            batch_size=batch_size,
            show_progress_bar=show_progress,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

    def create_embedding(self, text: str):
        return self.encode([text])[0]

    def encode_single(self, text: str):
        return self.create_embedding(text)

