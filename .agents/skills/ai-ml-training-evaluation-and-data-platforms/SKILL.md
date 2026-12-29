---
name: ai-ml-training-evaluation-and-data-platforms
description: "Guides all AI and data sectors: leakage-free train/validation/test methodology, tabular ML, deep learning, computer vision, audio/speech, NLP/LLMs, fine-tuning/DPO, RAG (gemini-embedding-2), deterministic eval harnesses, MLOps, lakehouse ETL pipelines, and low-latency inference serving. Use for data engineering, ML training/testing, AI benchmarks, or production AI systems."
---

# All-Sector AI/ML Training, Train/Test Evaluation, and Data Platforms

Enforces rigorous scientific train/test discipline and production data engineering across **every AI sub-sector**: Classical/Tabular ML, Time-Series Forecasting, Computer Vision, Speech/Audio AI, Generative LLMs, Multimodal RAG, Autonomous Agents, Recommender Systems, and Real-Time Inference Serving. Pair with rule [`17-frontier-computing-web3-and-quantum`](../../rules/17-frontier-computing-web3-and-quantum.md) and real-world failure/practice playbooks in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 1. Bulletproof Train / Validation / Test Discipline (Zero Leakage)

1. **Split Before Any Fit**: Partition `Train / Validation / Held-Out Test` *before* computing scalers, vocabulary/tokenizers, target encodings, missing-value imputers, PCA, SMOTE, or vector-index thresholds. Fit preprocessing strictly on `Train` and `.transform()` `Val` and `Test`.
2. **Match Split Topology to Reality**:
   - *Time-dependent / forecasting*: Strict **temporal forward-chaining split** (never train on Thursday to "predict" Tuesday!).
   - *User / patient / device / document chunks*: **Group-stratified split** (`GroupKFold` / `StratifiedGroupKFold`) so zero records from the same user, patient, or source document leak across train and test.
3. **Lock the Vault on `Test`**: Tune hyperparameters, prompts, and model architectures exclusively on `Validation` (or nested CV). Evaluate `Held-Out Test` **once** at final sign-off, reporting bootstrap `95%` confidence intervals and slice performance across underrepresented/edge subgroups.

## 2. Sub-Sector Engineering Playbooks

- **Tabular, Forecasting & Econometrics**: Benchmark regularized linear/ridge + gradient-boosted trees (`LightGBM`/`XGBoost`/`CatBoost`) + naive seasonal baseline *before* deep neural nets; check calibration (`Brier score` / reliability curves) whenever probabilities drive money or clinical triage.
- **Generative AI, Fine-Tuning & Agent Evals**:
  - Climb the **Complexity Ladder** in order: *Prompt + Schema Structured Output -> Hybrid BM25 (`FTS5`) + Dense Vector RAG (`gemini-embedding-2`) with Table-Aware Structural Chunking & `RRF` + Cross-Encoder Reranking -> Tool/MCP Grounding -> LoRA/SFT/DPO Fine-Tuning* (fine-tune for style/latency/compact routing, never as a substitute for volatile factual retrieval!).
  - **Guarded Read-Only `SQL` (`DuckDB`/`Postgres`) Over Chatty Tool Joins**: When agents query structured/relational data, expose a tenant-scoped, read-only SQL semantic view (`STATEMENT_TIMEOUT`, row `LIMIT`) instead of forcing the LLM to manually join 20 REST microservice tool outputs in context.
  - **Layered AI Caching**: Combine prompt-prefix KV caching (static instructions/schemas placed first!) with deterministic tool-output caching so cache misses never trigger redundant multi-dollar tool loops.
  - Build a **Golden Eval Dataset (`>= 50–200` real failure/edge cases)** scoring faithfulness, grounded abstention (*"I don't know"* when context lacks answer), schema validity, latency (`TTFT`, `p95`), and cost per 1,000 tasks.
- **Computer Vision, Audio & Multimodal**: Deduplicate near-identical frames/clips across splits using perceptual hashes/embeddings before training; evaluate `mAP/IoU` (vision) or `WER/CER` (speech) stratified by lighting, accent, noise SNR, and device hardware.
- **Inference Serving & MLOps**: Verify training-serving feature parity, quantize carefully (`FP16`/`BF16` -> `INT8`/`FP8`/`4-bit AWQ` only after measuring Golden Eval delta!), enforce token/concurrency budgets, and monitor live drift.

## 3. Data Platform & Lakehouse Hygiene

- **Idempotent Pipelines**: Every batch or streaming job (`SQL`/`dbt`/`DuckDB`/`Polars`/`Spark`/`Iceberg`) must produce identical row counts and aggregates when re-run for `YYYY-MM-DD`. Enforce schema contracts, null/uniqueness assertions, and row-count reconciliation at every stage boundary.

## 4. Verification Checklist

- [ ] Zero entity, temporal, or preprocessing leakage between Train, Validation, and Test sets
- [ ] Simple baseline benchmarked on the exact same split and metric alongside proposed model
- [ ] Reproducibility locked: random seeds, dataset hash/version, runtime lockfile, and hardware noted
