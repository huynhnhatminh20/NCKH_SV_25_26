import gc
import re

import numpy as np
import torch
from sklearn.feature_extraction.text import TfidfVectorizer
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

from .utils import free_gpu_memory


def extractive_summarize(text: str, max_sentences: int = 3) -> str:
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if len(s.strip()) > 20]
    if len(sentences) <= max_sentences:
        return " ".join(sentences)
    try:
        tfidf = TfidfVectorizer(stop_words="english").fit_transform(sentences)
        scores = np.asarray(tfidf.sum(axis=1)).flatten()
        best = sorted(np.argsort(scores)[-max_sentences:])
        return " ".join([sentences[i] for i in best])
    except Exception:
        return " ".join(sentences[:max_sentences])


class SummarizationModel:
    def __init__(self, model_name: str = "google/medgemma-1.5-4b-it", device: str = "cuda", max_input_words: int = 400):
        self.max_input_words = max_input_words
        self.model_name = model_name
        self.device = device
        self.abstractive_available = True
        self._tokenizer = None
        self._model = None
        self.load()

    def load(self):
        if self._model is not None and self._tokenizer is not None:
            return
        free_gpu_memory("before summarizer load")
        try:
            bnb = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_quant_type="nf4",
                bnb_4bit_compute_dtype=torch.float16,
                bnb_4bit_use_double_quant=True,
            )
            self._tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self._model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                quantization_config=bnb,
                device_map="auto",
                trust_remote_code=True,
            )
            self._model.eval()
            self.abstractive_available = True
        except Exception:
            self.abstractive_available = False
            self._tokenizer = None
            self._model = None
        free_gpu_memory("after summarizer load")

    def summarize(self, text: str, max_length: int = 150, min_length: int = 30) -> str:
        if not self.abstractive_available or self._model is None or self._tokenizer is None:
            return extractive_summarize(text, 4)

        words = text.split()
        if len(words) > self.max_input_words:
            text = " ".join(words[: self.max_input_words])

        prompt = (
            "<bos><start_of_turn>user\n"
            "You are an expert medical summarizer for VA/DoD clinical practice guidelines. "
            "Summarize the following guideline text in 4-5 concise sentences. "
            "You MUST preserve all drug names, numeric thresholds, dosages, recommendation grades, "
            "and diagnostic criteria. Output the summary directly.\n\n"
            f"{text}\n"
            "<end_of_turn>\n"
            "<start_of_turn>model\n"
        )
        inputs = self._tokenizer(prompt, return_tensors="pt", add_special_tokens=False).to(self.device)
        with torch.no_grad():
            out = self._model.generate(
                **inputs,
                max_new_tokens=max_length,
                min_new_tokens=min_length,
                do_sample=False,
                pad_token_id=self._tokenizer.eos_token_id,
                eos_token_id=self._tokenizer.eos_token_id,
            )
        summary = self._tokenizer.decode(out[0][inputs.input_ids.shape[1] :], skip_special_tokens=True).strip()
        summary = re.sub(r"<unused\d+>.*", "", summary, flags=re.DOTALL)
        summary = re.sub(r"\[/?INST\]", "", summary)
        summary = re.sub(r"\n{3,}", "\n\n", summary).strip()
        if len(summary) < 50:
            return extractive_summarize(text, 4)
        return summary

    def unload(self):
        if self._model is not None:
            del self._model
        if self._tokenizer is not None:
            del self._tokenizer
        self._model = None
        self._tokenizer = None
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

