import re

import faiss
import numpy as np
import torch
from rank_bm25 import BM25Okapi
from tqdm.auto import tqdm
from transformers import (
    DPRContextEncoder,
    DPRContextEncoderTokenizer,
    DPRQuestionEncoder,
    DPRQuestionEncoderTokenizer,
)

from .tokenization import count_tokens


class BM25Retriever:
    def __init__(self, chunks):
        self.chunks = chunks
        self.tokenized_chunks = [re.findall(r"\b\w+\b", c.lower()) for c in chunks]
        self.bm25 = BM25Okapi(self.tokenized_chunks)

    def retrieve(self, query: str, top_k: int = 5):
        scores = self.bm25.get_scores(re.findall(r"\b\w+\b", query.lower()))
        return [self.chunks[i] for i in np.argsort(scores)[-top_k:][::-1]]

    def retrieve_with_scores(self, query: str, top_k: int = 5):
        scores = self.bm25.get_scores(re.findall(r"\b\w+\b", query.lower()))
        return [(self.chunks[i], float(scores[i])) for i in np.argsort(scores)[-top_k:][::-1]]

    def retrieve_token_budget(self, query: str, token_budget: int = 2000):
        scores = self.bm25.get_scores(re.findall(r"\b\w+\b", query.lower()))
        sorted_idx = np.argsort(scores)[::-1]
        result, total_tokens = [], 0
        for i in sorted_idx:
            chunk_tokens = count_tokens(self.chunks[i])
            if total_tokens + chunk_tokens > token_budget:
                break
            result.append(self.chunks[i])
            total_tokens += chunk_tokens
        return result


class DPRRetriever:
    def __init__(self, chunks, device: str = "cuda"):
        self.chunks = chunks
        self.device = device
        self.tokenizer = DPRContextEncoderTokenizer.from_pretrained("facebook/dpr-ctx_encoder-single-nq-base")
        dtype = torch.float16 if device == "cuda" else torch.float32
        self.model = DPRContextEncoder.from_pretrained("facebook/dpr-ctx_encoder-single-nq-base", torch_dtype=dtype).to(device)
        self.model.eval()
        self.embeddings = self._encode_batch(chunks)
        dim = self.embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dim)
        norms = np.linalg.norm(self.embeddings, axis=1, keepdims=True)
        self.index.add((self.embeddings / norms).astype(np.float32))
        self._q_tokenizer = None
        self._q_model = None

    def _encode_batch(self, texts, batch_size: int = 32):
        all_embs = []
        for i in tqdm(range(0, len(texts), batch_size), desc="DPR encoding"):
            batch = texts[i : i + batch_size]
            inputs = self.tokenizer(batch, return_tensors="pt", max_length=512, truncation=True, padding=True)
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            with torch.no_grad():
                out = self.model(**inputs)
            all_embs.append(out.pooler_output.cpu().float().numpy())
        return np.vstack(all_embs)

    def _encode_query(self, query: str):
        if self._q_tokenizer is None:
            self._q_tokenizer = DPRQuestionEncoderTokenizer.from_pretrained("facebook/dpr-question_encoder-single-nq-base")
            dtype = torch.float16 if self.device == "cuda" else torch.float32
            self._q_model = DPRQuestionEncoder.from_pretrained("facebook/dpr-question_encoder-single-nq-base", torch_dtype=dtype).to(self.device)
            self._q_model.eval()
        inputs = self._q_tokenizer(query, return_tensors="pt", max_length=512, truncation=True)
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        with torch.no_grad():
            out = self._q_model(**inputs)
        q = out.pooler_output.cpu().float().numpy()
        return (q / np.linalg.norm(q)).astype(np.float32)

    def retrieve(self, query: str, top_k: int = 5):
        q = self._encode_query(query).reshape(1, -1)
        _, idx = self.index.search(q, top_k)
        return [self.chunks[i] for i in idx[0]]

    def retrieve_with_scores(self, query: str, top_k: int = 5):
        q = self._encode_query(query).reshape(1, -1)
        dists, idx = self.index.search(q, top_k)
        return [(self.chunks[i], float(dists[0][j])) for j, i in enumerate(idx[0])]

    def retrieve_token_budget(self, query: str, token_budget: int = 2000):
        q = self._encode_query(query).reshape(1, -1)
        k_large = min(len(self.chunks), 200)
        _, idx = self.index.search(q, k_large)
        result, total_tokens = [], 0
        for i in idx[0]:
            chunk_tokens = count_tokens(self.chunks[i])
            if total_tokens + chunk_tokens > token_budget:
                break
            result.append(self.chunks[i])
            total_tokens += chunk_tokens
        return result


class PubMedBERTRetriever:
    def __init__(self, chunks, embedding_model):
        self.chunks = chunks
        self.embedding_model = embedding_model
        self.embeddings = embedding_model.encode(chunks, batch_size=32, show_progress=True)

    def retrieve(self, query: str, top_k: int = 5):
        q_emb = self.embedding_model.encode_single(query)
        scores = np.dot(self.embeddings, q_emb)
        return [self.chunks[i] for i in np.argsort(scores)[-top_k:][::-1]]

    def retrieve_with_scores(self, query: str, top_k: int = 5):
        q_emb = self.embedding_model.encode_single(query)
        scores = np.dot(self.embeddings, q_emb)
        top_idx = np.argsort(scores)[-top_k:][::-1]
        return [(self.chunks[i], float(scores[i])) for i in top_idx]

    def retrieve_token_budget(self, query: str, token_budget: int = 2000):
        q_emb = self.embedding_model.encode_single(query)
        scores = np.dot(self.embeddings, q_emb)
        sorted_idx = np.argsort(scores)[::-1]
        result, total_tokens = [], 0
        for i in sorted_idx:
            chunk_tokens = count_tokens(self.chunks[i])
            if total_tokens + chunk_tokens > token_budget:
                break
            result.append(self.chunks[i])
            total_tokens += chunk_tokens
        return result

