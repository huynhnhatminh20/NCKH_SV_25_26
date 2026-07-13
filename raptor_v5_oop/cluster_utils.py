from typing import Dict

import numpy as np
import umap
from sklearn.mixture import GaussianMixture


def perform_umap_reduction(embeddings, n_components: int, n_neighbors: int, metric: str = "cosine"):
    try:
        reducer = umap.UMAP(
            n_neighbors=n_neighbors,
            n_components=n_components,
            metric=metric,
            random_state=42,
        )
        return reducer.fit_transform(embeddings)
    except Exception:
        return embeddings


def _fit_gmm_bic(n: int, embeddings, random_state: int):
    try:
        gm = GaussianMixture(n_components=n, random_state=random_state)
        gm.fit(embeddings)
        return gm.bic(embeddings)
    except Exception:
        return float("inf")


def get_optimal_clusters_bic(embeddings, max_clusters: int = 15, random_state: int = 42, n_jobs: int = 2) -> int:
    del n_jobs
    n_samples = len(embeddings)
    max_clusters = min(max_clusters, n_samples)
    if max_clusters <= 1:
        return 1
    candidates = list(range(1, max_clusters))
    bics = [_fit_gmm_bic(n, embeddings, random_state) for n in candidates]
    return candidates[int(np.argmin(bics))]


def gmm_soft_clustering(embeddings, threshold: float = 0.1, random_state: int = 42, max_clusters: int = 15, n_jobs: int = 2):
    n_samples = len(embeddings)
    if n_samples <= 1:
        return [[0] for _ in range(n_samples)], 1

    n_clusters = get_optimal_clusters_bic(
        embeddings,
        max_clusters=min(max_clusters, n_samples),
        random_state=random_state,
        n_jobs=n_jobs,
    )
    gm = GaussianMixture(n_components=n_clusters, random_state=random_state)
    gm.fit(embeddings)
    probs = gm.predict_proba(embeddings)

    labels = []
    for prob in probs:
        assigned = [int(idx) for idx in np.where(prob > threshold)[0]]
        if not assigned:
            assigned = [int(np.argmax(prob))]
        labels.append(assigned)
    return labels, n_clusters


def reverse_mapping(layer_to_nodes: Dict[int, list]) -> Dict[int, int]:
    return {node.index: layer for layer, nodes in layer_to_nodes.items() for node in nodes}


def distances_from_embeddings(query_embedding, embeddings, distance_metric: str = "cosine"):
    if distance_metric == "cosine":
        return [1.0 - float(np.dot(query_embedding, e)) for e in embeddings]
    raise ValueError(f"Unsupported metric: {distance_metric}")

