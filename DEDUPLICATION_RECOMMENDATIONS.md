<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Semantic Deduplication: Expert Recommendations

## Challenge Summary
Consolidate duplicate/near-duplicate content blocks within subsystem/category folders after Archivist Pass 1 (before Pass 2 narrative reordering). Must work on ~5000 blocks, run on laptop (7B quantized), complete in hours.

---

## Recommendation 1: Gemini

### Architecture: Embed-Cluster-Merge (Ollama-Native Stack)

**Stack**:
- Embedder: `mxbai-embed-large` (via Ollama)
- LLM: `qwen2.5:7b` (via Ollama)
- Orchestrator: Python (client-only, no local model loading)

**Why mxbai-embed-large**:
- SOTA open-weights embedding model
- Handles "vision" vs "detail" nuance better than alternatives
- 512 sequence length, graceful truncation for large blocks (20KB)
- Higher confidence in semantic distance → can use higher clustering threshold

**Algorithm**: Hierarchical Agglomerative Clustering
- Distance metric: Euclidean on normalized vectors (= Cosine similarity)
- Linkage: Average
- Threshold: 0.18 (tunable: 0.10 strict, 0.25 loose)
- Merge: LLM-based consolidation via Qwen prompt

**Implementation Notes**:
- Embed ALL blocks first → Cluster → LLM merge (avoid interleaving to prevent VRAM overflow)
- Qwen KV cache grows 1-2GB during long merges; clear embedding activations before generation
- **Bonus**: Save embeddings to JSON for Pass 2 narrative flow pre-computation

**Key Tuning**:
- `CLUSTER_DISTANCE_THRESHOLD = 0.18` (start here, adjust ±0.05 if too loose/strict)
- Temperature: 0.0 (deterministic merging)
- Context window: 8192 tokens (safe for 20KB blocks)

**Dependencies**:
```
pip install scikit-learn numpy requests tqdm
```

**Provided Code**: Full Python implementation (SemanticDeduplicator class) using Ollama API

---

## Recommendation 2: [Awaiting Claude/GPT-4]

---

## Recommendation 3: [Awaiting other models]

---

## Evaluation Criteria (For Comparing Recommendations)

- **Speed**: Embedding time + clustering time + merge time (target: < 1 hour for 5000 blocks)
- **Accuracy**: Correctly identifies duplicates without false positives (merge unrelated concepts)
- **Simplicity**: Code complexity, dependencies, tuning parameters
- **VRAM**: Can run on laptop without crashes (< 16GB peak usage)
- **Output Quality**: Merged blocks preserve all unique information (lossless)

---

## Status

- ✅ Gemini: Complete implementation provided
- ⏳ Claude: Awaiting recommendation
- ⏳ Other models: Awaiting recommendations

**Next**: Compare approaches, select implementation strategy
