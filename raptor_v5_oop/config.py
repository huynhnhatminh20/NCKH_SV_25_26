from dataclasses import dataclass
import os
import torch


@dataclass
class BenchmarkConfig:
    embedding_model_name: str = "pritamdeka/S-PubMedBert-MS-MARCO"
    summarization_model_name: str = "google/medgemma-1.5-4b-it"
    chunk_size: int = 512
    chunk_overlap: int = 50
    raptor_num_layers: int = 4
    raptor_reduction_dim: int = 10
    raptor_clustering_threshold: float = 0.1
    raptor_max_cluster_tokens: int = 3500
    summarization_max_words: int = 400
    bic_max_clusters: int = 8
    bic_n_jobs: int = 2
    top_k: int = 5
    traversal_start_layer: int = -1
    bootstrap_n: int = 1000
    ci_alpha: float = 0.05
    save_dir: str = "."
    output_file: str = "raptor_cpg_results_v5.json"
    device: str = "cuda" if torch.cuda.is_available() else "cpu"

    def resolve_paths(self) -> "BenchmarkConfig":
        self.output_file = os.path.join(self.save_dir, self.output_file)
        return self

