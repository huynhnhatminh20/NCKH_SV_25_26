import torch


RAG_PROMPT = (
    "You are a clinical assistant. Answer the question using ONLY the provided context. "
    "Be specific and include exact values (dosages, thresholds, drug names) when present.\n\n"
    "Context:\n{context}\n\n"
    "Question: {question}\n\n"
    "Answer:"
)


class RAGGenerator:
    def __init__(self, tokenizer, model, max_context_tokens: int = 1800, max_new_tokens: int = 256):
        self.tokenizer = tokenizer
        self.model = model
        self.max_context_tokens = max_context_tokens
        self.max_new_tokens = max_new_tokens

    def generate(self, question: str, contexts):
        ctx_full = "\n\n".join(contexts)
        ctx_ids = self.tokenizer.encode(ctx_full, add_special_tokens=False)
        if len(ctx_ids) > self.max_context_tokens:
            ctx_full = self.tokenizer.decode(ctx_ids[: self.max_context_tokens], skip_special_tokens=True)

        prompt = RAG_PROMPT.format(context=ctx_full, question=question)
        msgs = [{"role": "user", "content": prompt}]
        tokenized = self.tokenizer.apply_chat_template(
            msgs,
            return_tensors="pt",
            add_generation_prompt=True,
            return_dict=True,
        )

        input_ids = tokenized["input_ids"].to(self.model.device)
        attention_mask = tokenized["attention_mask"].to(self.model.device)
        with torch.no_grad():
            out = self.model.generate(
                input_ids,
                attention_mask=attention_mask,
                max_new_tokens=self.max_new_tokens,
                do_sample=False,
                pad_token_id=self.tokenizer.eos_token_id,
            )
        return self.tokenizer.decode(out[0][input_ids.shape[1] :], skip_special_tokens=True).strip()


def generate_answer(generator: RAGGenerator, question: str, contexts, max_context_tokens: int = 1800) -> str:
    generator.max_context_tokens = max_context_tokens
    return generator.generate(question, contexts)

