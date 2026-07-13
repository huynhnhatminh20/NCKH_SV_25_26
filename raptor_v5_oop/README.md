# RAPTOR v5 OOP Package

This folder is a modular OOP refactor from `C:\Users\ASUS\Downloads\raptor-v5-official.ipynb`.

## Included files

- Core modules: config, tokenization, models, clustering, tree, retrievers, QA models
- Benchmark: `qa_benchmark.py` (`QA_BENCHMARK_V2`, 60 questions)
- Notebook demo: `demo.ipynb`

## How to use

Use from notebook (recommended), import directly from `raptor_v5_oop` and run step-by-step:

```python
from raptor_v5_oop import BenchmarkConfig, chunk_text, EmbeddingModel, RaptorTreeBuilder, RaptorRetriever, QA_BENCHMARK_V2
```

## Notes

- Input docs should be `.txt` files (one or many).
- `demo.ipynb` runs directly without `pipeline.py`.
- For MedGemma abstractive summarization, instantiate `SummarizationModel` and pass it to `RaptorTreeBuilder`.
