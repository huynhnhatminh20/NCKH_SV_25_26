import re
from typing import List
from transformers import AutoTokenizer


_chunk_tokenizer = None


def get_chunk_tokenizer(model_name: str = "pritamdeka/S-PubMedBert-MS-MARCO"):
    global _chunk_tokenizer
    if _chunk_tokenizer is None:
        _chunk_tokenizer = AutoTokenizer.from_pretrained(model_name)
    return _chunk_tokenizer


def count_tokens(text: str) -> int:
    return len(get_chunk_tokenizer().encode(text, add_special_tokens=False))


def _compute_overlap(sentences: List[str], overlap_tokens: int) -> List[str]:
    result, total = [], 0
    for sent in reversed(sentences):
        sent_tokens = count_tokens(sent)
        if total + sent_tokens > overlap_tokens and result:
            break
        result.insert(0, sent)
        total += sent_tokens
    return result


def chunk_text(text: str, max_tokens: int = 512, overlap_tokens: int = 50) -> List[str]:
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks, current_sentences, current_token_count = [], [], 0

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue

        sent_tokens = count_tokens(sentence)
        if sent_tokens > max_tokens:
            words, part, part_count = sentence.split(), [], 0
            for word in words:
                w_tokens = count_tokens(word)
                if part_count + w_tokens > max_tokens and part:
                    if current_sentences:
                        chunks.append(" ".join(current_sentences))
                        overlap = _compute_overlap(current_sentences, overlap_tokens)
                        current_sentences = list(overlap)
                        current_token_count = sum(count_tokens(s) for s in current_sentences)
                    chunks.append(" ".join(part))
                    part, part_count = [word], w_tokens
                else:
                    part.append(word)
                    part_count += w_tokens
            if part:
                current_sentences.extend(part)
                current_token_count = sum(count_tokens(s) for s in current_sentences)
            continue

        if current_token_count + sent_tokens > max_tokens and current_sentences:
            chunks.append(" ".join(current_sentences))
            overlap = _compute_overlap(current_sentences, overlap_tokens)
            current_sentences = list(overlap)
            current_token_count = sum(count_tokens(s) for s in current_sentences)

        current_sentences.append(sentence)
        current_token_count += sent_tokens

    if current_sentences:
        chunks.append(" ".join(current_sentences))

    return [c.strip() for c in chunks if c.strip()]

