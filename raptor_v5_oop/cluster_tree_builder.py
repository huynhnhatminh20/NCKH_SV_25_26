import numpy as np

from .cluster_utils import gmm_soft_clustering, perform_umap_reduction
from .tokenization import count_tokens


def perform_raptor_clustering(
    nodes,
    reduction_dim: int = 10,
    threshold: float = 0.1,
    max_cluster_tokens: int = 3500,
    verbose: bool = False,
    max_recursion_depth: int = 3,
    current_depth: int = 0,
    bic_max_clusters: int = 15,
    bic_n_jobs: int = 2,
):
    if len(nodes) <= 1:
        return [nodes] if nodes else []

    embeddings = np.array([node.embeddings for node in nodes])
    n_samples = len(embeddings)
    global_n_neighbors = int((n_samples - 1) ** 0.5)
    reduced_global = perform_umap_reduction(
        embeddings,
        min(reduction_dim, n_samples - 2),
        global_n_neighbors,
    )

    global_labels, n_global_clusters = gmm_soft_clustering(
        reduced_global,
        threshold,
        max_clusters=bic_max_clusters,
        n_jobs=bic_n_jobs,
    )
    if verbose:
        print(f"{'  ' * current_depth}Global: {n_global_clusters} clusters from {n_samples} nodes")

    all_local_labels = [[] for _ in range(n_samples)]
    total_local_clusters = 0

    for gid in range(n_global_clusters):
        group_indices = [i for i, labels in enumerate(global_labels) if gid in labels]
        if not group_indices:
            continue

        group_embeddings = embeddings[group_indices]
        if len(group_indices) <= reduction_dim + 1:
            for idx in group_indices:
                all_local_labels[idx].append(total_local_clusters)
            total_local_clusters += 1
        else:
            reduced_local = perform_umap_reduction(
                group_embeddings,
                min(reduction_dim, len(group_indices) - 2),
                10,
            )
            local_labels, n_local = gmm_soft_clustering(
                reduced_local,
                threshold,
                max_clusters=bic_max_clusters,
                n_jobs=bic_n_jobs,
            )
            for local_idx, node_idx in enumerate(group_indices):
                for local_label in local_labels[local_idx]:
                    all_local_labels[node_idx].append(local_label + total_local_clusters)
            total_local_clusters += n_local

    clusters = []
    unique_labels = set()
    for labels in all_local_labels:
        unique_labels.update(labels)

    for label in unique_labels:
        cluster_nodes = [nodes[i] for i, labels in enumerate(all_local_labels) if label in labels]
        if not cluster_nodes:
            continue
        if len(cluster_nodes) == 1:
            clusters.append(cluster_nodes)
            continue

        total_tokens = sum(count_tokens(n.text) for n in cluster_nodes)
        if total_tokens > max_cluster_tokens:
            if current_depth >= max_recursion_depth:
                step = max(2, len(cluster_nodes) // 4)
                for i in range(0, len(cluster_nodes), step):
                    clusters.append(cluster_nodes[i : i + step])
            else:
                subclusters = perform_raptor_clustering(
                    cluster_nodes,
                    reduction_dim=reduction_dim,
                    threshold=threshold,
                    max_cluster_tokens=max_cluster_tokens,
                    verbose=verbose,
                    max_recursion_depth=max_recursion_depth,
                    current_depth=current_depth + 1,
                    bic_max_clusters=bic_max_clusters,
                    bic_n_jobs=bic_n_jobs,
                )
                clusters.extend(subclusters)
        else:
            clusters.append(cluster_nodes)

    return clusters

