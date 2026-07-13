import numpy as np
from rouge_score import rouge_scorer
from bert_score import BERTScorer


def compute_rouge_l_recall(prediction: str, reference: str) -> float:
    scorer = rouge_scorer.RougeScorer(["rougeL"], use_stemmer=True)
    return float(scorer.score(reference, prediction)["rougeL"].recall)


def build_bert_scorer(device: str = "cuda", model_type: str = "roberta-large"):
    return BERTScorer(model_type=model_type, lang="en", rescale_with_baseline=False, device=device)


def compute_bert_score_recall(prediction: str, reference: str, scorer: BERTScorer) -> float:
    try:
        _, recall, _ = scorer.score([prediction], [reference])
        return float(recall[0])
    except Exception:
        return 0.0


def evaluate_retrieval(retrieved_texts, reference_answer: str, scorer: BERTScorer):
    context = " ".join(retrieved_texts)
    return {
        "rouge_l_recall": compute_rouge_l_recall(context, reference_answer),
        "bert_score_recall": compute_bert_score_recall(context, reference_answer, scorer),
    }


def bootstrap_ci(scores, n_bootstrap: int = 1000, alpha: float = 0.05, random_state: int = 42):
    rng = np.random.RandomState(random_state)
    scores = np.array(scores)
    n = len(scores)
    boot = [np.mean(rng.choice(scores, n, replace=True)) for _ in range(n_bootstrap)]
    return float(np.percentile(boot, 100 * alpha / 2)), float(np.percentile(boot, 100 * (1 - alpha / 2)))


def convert_to_native(obj):
    if isinstance(obj, dict):
        return {k: convert_to_native(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [convert_to_native(v) for v in obj]
    if isinstance(obj, (float, int, str, bool)) or obj is None:
        return obj
    if hasattr(obj, "item"):
        return obj.item()
    if hasattr(obj, "tolist"):
        return obj.tolist()
    if isinstance(obj, tuple):
        return list(obj)
    return obj


def reciprocal_rank(relevance_list):
    for i, rel in enumerate(relevance_list):
        if rel == 1:
            return 1.0 / (i + 1)
    return 0.0


def ndcg_at_k(relevance_list, k: int):
    def dcg(rels):
        return sum(r / np.log2(i + 2) for i, r in enumerate(rels[:k]))

    ideal = sorted(relevance_list, reverse=True)
    idcg = dcg(ideal)
    return dcg(relevance_list) / idcg if idcg > 0 else 0.0


def precision_at_k(relevance_list, k: int):
    if len(relevance_list) >= k:
        return sum(relevance_list[:k]) / k
    return sum(relevance_list) / len(relevance_list) if relevance_list else 0.0


def compute_metrics_from_annotations(annotations, k_values=(1, 3, 5)):
    mrr = []
    ndcg = {k: [] for k in k_values}
    prec = {k: [] for k in k_values}

    for row in annotations:
        rels = row["relevance_labels"]
        mrr.append(reciprocal_rank(rels))
        for k in k_values:
            ndcg[k].append(ndcg_at_k(rels, k))
            prec[k].append(precision_at_k(rels, k))

    return {
        "MRR": round(np.mean(mrr), 4) if mrr else float("nan"),
        **{f"nDCG@{k}": round(np.mean(ndcg[k]), 4) for k in k_values},
        **{f"P@{k}": round(np.mean(prec[k]), 4) for k in k_values},
    }

