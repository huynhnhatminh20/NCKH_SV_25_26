import numpy as np

from .tokenization import count_tokens


class RaptorRetriever:
    def __init__(self, tree, embedding_model, top_k: int = 5, selection_mode: str = "top_k", threshold: float = 0.5):
        self.tree = tree
        self.embedding_model = embedding_model
        self.top_k = top_k
        self.selection_mode = selection_mode
        self.threshold = threshold
        self._all_nodes = sorted(tree.all_nodes.values(), key=lambda n: n.index)
        self._all_embeddings = np.array([n.embeddings for n in self._all_nodes])

    def retrieve_collapsed(self, query: str, top_k: int = None):
        top_k = top_k if top_k is not None else self.top_k
        q_emb = self.embedding_model.encode_single(query)
        sims = np.dot(self._all_embeddings, q_emb)
        top_idx = np.argsort(sims)[-top_k:][::-1]
        selected_nodes = [self._all_nodes[i] for i in top_idx]
        context = "\n\n".join(n.text for n in selected_nodes)
        return selected_nodes, context

    def retrieve_collapsed_token_budget(self, query: str, token_budget: int = 2000):
        q_emb = self.embedding_model.encode_single(query)
        sims = np.dot(self._all_embeddings, q_emb)
        sorted_idx = np.argsort(sims)[::-1]
        selected_nodes = []
        total_tokens = 0
        for i in sorted_idx:
            node = self._all_nodes[i]
            node_tokens = count_tokens(node.text)
            if total_tokens + node_tokens > token_budget:
                break
            selected_nodes.append(node)
            total_tokens += node_tokens
        context = "\n\n".join(n.text for n in selected_nodes)
        return selected_nodes, context

    def retrieve_tree_traversal(
        self,
        query: str,
        top_k_per_layer: int = None,
        d: int = None,
        selection_mode: str = None,
        threshold: float = None,
        start_layer: int = -1,
    ):
        top_k = top_k_per_layer if top_k_per_layer is not None else self.top_k
        sel_mode = selection_mode if selection_mode is not None else self.selection_mode
        sim_threshold = threshold if threshold is not None else self.threshold
        max_depth = d if d is not None else self.tree.num_layers + 1

        if not self.tree.root_nodes:
            return self.retrieve_collapsed(query, top_k)

        q_emb = self.embedding_model.encode_single(query)
        if start_layer >= 0 and start_layer in self.tree.layer_to_nodes:
            candidate_nodes = list({n.index: n for n in self.tree.layer_to_nodes[start_layer]}.values())
        else:
            candidate_nodes = list(self.tree.root_nodes.values())

        all_selected = []
        layers_traversed = 0

        while candidate_nodes and layers_traversed < max_depth:
            node_sims = [(node, float(np.dot(node.embeddings, q_emb))) for node in candidate_nodes]
            node_sims.sort(key=lambda x: x[1], reverse=True)

            if sel_mode == "threshold":
                selected = [n for n, sim in node_sims if sim > sim_threshold]
                if not selected and node_sims:
                    selected = [node_sims[0][0]]
            else:
                selected = [n for n, _ in node_sims[:top_k]]

            all_selected.extend(selected)
            layers_traversed += 1

            child_indices = []
            for node in selected:
                child_indices.extend(node.children)
            child_indices = list(dict.fromkeys(child_indices))
            candidate_nodes = [self.tree.all_nodes[i] for i in child_indices if i in self.tree.all_nodes]

        if not all_selected:
            return self.retrieve_collapsed(query, top_k)

        seen, unique_nodes = set(), []
        for node in all_selected:
            if node.index not in seen:
                seen.add(node.index)
                unique_nodes.append(node)

        context = "\n\n".join(n.text for n in unique_nodes)
        return unique_nodes, context

    def retrieve_collapsed_texts(self, query: str, top_k: int = None):
        _, context = self.retrieve_collapsed(query, top_k)
        return context.split("\n\n") if context else []

    def retrieve_traversal_texts(self, query: str, top_k_per_layer: int = None, d: int = None, selection_mode: str = None, threshold: float = None):
        _, context = self.retrieve_tree_traversal(query, top_k_per_layer, d, selection_mode, threshold)
        return context.split("\n\n") if context else []

    def retrieve_collapsed_token_budget_texts(self, query: str, token_budget: int = 2000):
        _, context = self.retrieve_collapsed_token_budget(query, token_budget)
        return context.split("\n\n") if context else []

