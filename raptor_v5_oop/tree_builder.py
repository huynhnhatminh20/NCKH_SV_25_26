from .cluster_tree_builder import perform_raptor_clustering
from .tree_structures import RaptorNode, RaptorTree


class RaptorTreeBuilder:
    def __init__(self, embedding_model, summarization_model, config):
        self.embedding_model = embedding_model
        self.summarization_model = summarization_model
        self.config = config

    def build_tree(self, chunks, verbose: bool = True):
        if verbose:
            print(
                f"Building RAPTOR tree from {len(chunks)} chunks "
                f"(threshold={self.config.raptor_clustering_threshold})"
            )

        leaf_nodes = self._create_leaf_nodes(chunks)
        tree = RaptorTree()
        tree.leaf_nodes = {n.index: n for n in leaf_nodes}
        tree.layer_to_nodes[0] = leaf_nodes
        for node in leaf_nodes:
            tree.all_nodes[node.index] = node

        current_layer_nodes = {node.index: node for node in leaf_nodes}

        for layer in range(1, self.config.raptor_num_layers + 1):
            node_list = list(current_layer_nodes.values())
            if len(node_list) <= self.config.raptor_reduction_dim + 1:
                break

            clusters = perform_raptor_clustering(
                node_list,
                reduction_dim=self.config.raptor_reduction_dim,
                threshold=self.config.raptor_clustering_threshold,
                max_cluster_tokens=self.config.raptor_max_cluster_tokens,
                verbose=verbose,
                bic_max_clusters=self.config.bic_max_clusters,
                bic_n_jobs=self.config.bic_n_jobs,
            )
            if len(clusters) <= 1:
                break

            new_layer_nodes = {}
            next_index = max(tree.all_nodes.keys()) + 1 if tree.all_nodes else 0
            for cluster in clusters:
                combined = "\n\n".join([n.text for n in cluster])
                max_words = self.config.summarization_max_words
                words = combined.split()
                combined_truncated = " ".join(words[:max_words]) if len(words) > max_words else combined
                summary = self.summarization_model.summarize(combined_truncated)
                parent = RaptorNode(
                    text=summary,
                    index=next_index,
                    children={n.index for n in cluster},
                    layer=layer,
                )
                parent.embeddings = self.embedding_model.encode_single(summary)
                new_layer_nodes[next_index] = parent
                tree.all_nodes[next_index] = parent
                next_index += 1

            tree.layer_to_nodes[layer] = list(new_layer_nodes.values())
            tree.num_layers = layer
            current_layer_nodes = new_layer_nodes
            if verbose:
                print(f"Layer {layer}: {len(new_layer_nodes)} nodes")

        tree.root_nodes = dict(current_layer_nodes)
        return tree

    def _create_leaf_nodes(self, chunks):
        embeddings = self.embedding_model.encode(chunks, show_progress=True)
        return [
            RaptorNode(text=chunk, index=i, children=set(), embeddings=emb, layer=0)
            for i, (chunk, emb) in enumerate(zip(chunks, embeddings))
        ]

