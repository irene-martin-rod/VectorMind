# VectorMind

**An Open-Source Scientific Information Retrieval Engine**

VectorMind is a modular information retrieval engine designed to benchmark and compare lexical, semantic, and hybrid search approaches over scientific literature.

The project focuses on reproducible experimentation, retrieval quality evaluation, and efficient local execution without requiring paid APIs or specialized hardware.

**Project status:** Early development.

## Key Features

VectorMind aims to provide:

- **Lexical Retrieval:** BM25-based document retrieval.
- **Semantic Retrieval:** Dense vector representations using Sentence Transformers.
- **Hybrid Retrieval:** Rank fusion combining lexical and semantic search.
- **Evaluation Framework:** Standard information retrieval metrics for measuring retrieval quality.
- **Reproducibility:** Configurable experiments, consistent evaluation protocols, and traceable results.
- **Local Execution:** Designed to run locally without paid external services or mandatory GPU acceleration.

## Initial Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| Dataset | SciFact (BEIR) |
| Embedding Model | all-MiniLM-L6-v2 |
| Lexical Retrieval | BM25 (`rank-bm25`) |
| Dense Retrieval | Sentence Transformers |
| Vector Operations | NumPy |
| Data Processing | Pandas |
| Configuration | YAML |
| Hybrid Retrieval | Reciprocal Rank Fusion (RRF) |
| Evaluation | NDCG@10, Recall@10, MRR@10 |
| Testing | Pytest |
| Code Quality | Ruff |


## Dataset

VectorMind uses SciFact, a scientific information retrieval benchmark included in BEIR.

SciFact contains scientific article abstracts, scientific claims used as queries, and relevance judgments connecting queries to relevant documents.

## Dataset Overview

| **Component** | **Records** |
| --- | --- |
| Scientific documents | 5,183 |
| Queries | 1,109 |
| Training relevance judgments | 919 |
| Test relevance judgments | 339 |

## Exploratory Data Analysis

An initial exploratory data analysis was conducted to assess dataset structure, data quality, text characteristics, and relevance judgments.

Key findings:

- No missing values or duplicated rows were detected.
- All corpus and query identifiers are unique.
- All query and document references in the training and test relevance judgments point to existing records.
- Average document length is approximately 215 words, including title and abstract.
- Average query length is approximately 12 words.
- Most queries with relevance judgments have one relevant document.

## Retrieval Text Preparation

The initial retrieval text representation follows two decisions:

- Document text: concatenation of the scientific article title and abstract.
- Query text: the original query text field.

Original dataset fields are preserved, and retrieval-ready fields are created separately.

The complete exploratory analysis is available in `notebooks/01_scifact_exploration.ipynb`.

## Dataset Licensing

SciFact is distributed under its own license, independently of VectorMind's source code license. Its attribution and redistribution conditions must be respected when using or adapting the dataset.

## Project Structure

```text
vectormind/
│
├── artifacts/
|
├── configs/
│   └── baseline.yaml
│
├── data/
│   ├── raw/
|   |   └── scifact/
|   |       ├── corpus/
|   |       ├── queries/
|   |       └── qrels/
│   └── processed/
│
├── notebooks/
│   └── 01_scifact_exploration.ipynb
|
├── reports/
│   ├── metrics/
│   └── figures/
│
├── scripts/
│   ├── download_dataset.py
│   └── inspect_dataset.py
|
├── src/
│   └── vectormind/
│       ├── __init__.py
│       │
│       ├── data/
│       │   └── __init__.py
│       │
│       ├── indexing/
│       │   └── __init__.py
│       │
│       ├── retrieval/
│       │   └── __init__.py
│       │
│       └── evaluation/
│           └── __init__.py
│
├── tests/
│
├── .gitignore
├── LICENSE
├── README.md
└── pyproject.toml
```

### Directory Overview

| Directory | Purpose |
|---|---|
| `configs/` | Experiment configurations and baseline parameters. |
| `data/raw/` | Original datasets, kept separate from processed data. |
| `data/processed/` | Cleaned and transformed datasets ready for retrieval experiments. |
| `artifacts/` | Generated model artifacts, embeddings, and intermediate outputs. |
| `reports/metrics/` | Evaluation metrics and benchmark results. |
| `reports/figures/` | Visualizations and experiment charts. |
| `notebooks/` | Exploratory analysis and experimental investigations. |
| `src/vectormind/data/` | Dataset loading, validation, and preprocessing. |
| `src/vectormind/indexing/` | Document indexing and vector index management. |
| `src/vectormind/retrieval/` | Lexical, semantic, and hybrid retrieval methods. |
| `src/vectormind/evaluation/` | Retrieval evaluation metrics and benchmarking utilities. |
| `scripts/` | Executable scripts for running experiments and project tasks. |
| `tests/` | Automated tests for project components. |

## Project Roadmap

- [x] **v0.1 — Foundation:** Repository structure, environment setup, dataset loading, and data validation.
- [ ] **v0.1 — Data Pipeline:** Reusable dataset loading, preprocessing, and automated data validation.
- [ ] **v0.2 — Retrieval Baselines:** BM25 and dense retrieval implementations.
- [ ] **v0.3 — Evaluation:** Reproducible benchmarks, retrieval metrics, and performance reporting.
- [ ] **v0.4 — Hybrid Retrieval:** Reciprocal Rank Fusion combining lexical and semantic results.
- [ ] **v1.0 — Integrated Retrieval Engine:** Complete retrieval pipeline, documented experiments, and evaluation results.

## Project Principles

1. Reproducibility over complexity.
2. Measurable improvements over assumptions.
3. Modular and maintainable architecture.
4. Zero-cost development and experimentation.
5. Hardware-independent design.
6. Open-source technologies and transparent evaluation.
7. Clear separation between experimental results and verified improvements.

## License

This project is licensed under the MIT License.

**Note:** The dataset and embedding model have their own independent licenses and usage conditions. Their terms must be respected separately from the project's source code license.
