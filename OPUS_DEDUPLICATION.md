<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Semantic Deduplication Recommendation: Claude Opus

## Executive Summary

**Approach**: Hybrid (Embeddings + LLM Validation)  
**Embedder**: nomic-embed-text (via Ollama)  
**Similarity**: Pairwise cosine matrix  
**Clustering**: Union-Find (connected components)  
**Validation**: LLM per candidate pair (MERGE vs DISTINCT)  
**Merge Strategy**: LLM synthesizes combined block with provenance  
**Timeline**: Hours scale  
**Parallelization**: Supports multiple Ollama endpoints

---

## Why Hybrid (Not Pure Embedding or Pure LLM)

| Approach | Pros | Cons |
|----------|------|------|
| Pure Embeddings | Fast, no LLM calls | Can't distinguish "same idea" vs "related but different" — false positives |
| Pure LLM | Perfect accuracy | O(n²) = 190 comparisons × 300 folders = 57,000 LLM calls |
| **Hybrid** | **Best of both** | Slightly more complex |

**Hybrid wins**: Embeddings filter to ~10-30 candidate pairs per file, LLM validates only those.

---

## Architecture

### Algorithm

```
For each file (vision.md or detail.md):
  1. Parse blocks from file (# Header + > **TAGS**: pattern)
  2. Embed all blocks (nomic-embed-text via Ollama)
  3. Compute pairwise cosine similarity matrix
  4. Find candidate pairs where similarity > 0.72
  5. For each candidate pair:
     - LLM decides: DISTINCT or MERGE
     - If MERGE: LLM synthesizes combined block
  6. Build merge groups (transitive closure via Union-Find)
  7. Output: deduplicated blocks with provenance
```

### Technology Stack

| Component | Choice | Rationale |
|-----------|--------|-----------|
| Embedding | nomic-embed-text via Ollama | 8192 token context (handles 20KB), 137MB, excellent quality |
| Similarity | Cosine via numpy | Built-in, fast |
| Clustering | Union-Find (connected components) | Simpler than DBSCAN for small N (~15-20 blocks/file) |
| Merge Decision | Qwen 2.5 7B via Ollama | Already available, good at structured decisions |
| Merge Synthesis | Same Qwen 2.5 7B | One prompt: decide + synthesize if needed |

---

## Threshold Rationale

Based on nomic-embed-text behavior with technical/vision content:

| Range | Action |
|-------|--------|
| > 0.85 | Near-certain duplicate (could auto-merge, but LLM validation is cheap) |
| 0.72 - 0.85 | Candidate zone (LLM decides) |
| < 0.72 | Distinct (skip LLM) |

**The 0.72 threshold is conservative** — catches false negatives. LLM prevents false positives.

---

## Key Design Decisions

| Decision | Rationale |
|----------|-----------|
| 0.72 threshold | Conservative - catches false negatives. LLM prevents false positives. Tunable via `--threshold` |
| Union-Find | Handles transitive merges correctly. If blocks 1,2 merge AND blocks 2,3 merge, all three become one group |
| Parallel LLM | Supports multiple Ollama endpoints for speed (configure `OLLAMA_ENDPOINTS` list) |
| Low temperature (0.1) | Consistent merge decisions |
| Provenance tracking | Output includes `> **SOURCES**: L5, L23 (2 blocks)` so you can trace back |

---

## Parallelization Strategy

With 4 Ollama instances:

- **Embedding phase**: Sequential (fast enough, embedding model is separate from LLM)
- **LLM validation phase**: Parallel across 4 instances
  - Round-robin distribute candidate pairs
  - Each instance: receive pair → decide+merge → return result

---

## Usage

```bash
# Single file
python semantic_dedup.py --input path/to/vision.md --output path/to/vision_deduped.md

# Entire directory (finds all vision.md and detail.md)
python semantic_dedup.py --input-dir path/to/subsystem/

# Adjust threshold
python semantic_dedup.py --input vision.md --threshold 0.80
```

---

## Pre-flight Checklist

```bash
# Pull the embedding model
ollama pull nomic-embed-text

# Verify Qwen is available
ollama list  # Should show qwen2.5:7b

# Test the endpoint
curl http://localhost:11434/api/tags
```

---

## Test Suite

```bash
# Run without Ollama (unit tests only)
pytest test_semantic_dedup.py -v -m "not integration"

# Run with Ollama (full integration)
pytest test_semantic_dedup.py -v
```

---

## Implementation Files Provided

1. **semantic_dedup.py** — Complete implementation
2. **test_semantic_dedup.py** — Test suite

*(Note: Opus provided actual code files separately)*

---

## Comparison to Other Approaches

| Aspect | Gemini (mxbai) | Deepthink (nomic+FAISS) | Opus (nomic+UnionFind) |
|--------|----------------|-------------------------|------------------------|
| Embedder | mxbai-embed-large (Ollama) | nomic-embed-text-v1 (HuggingFace) | nomic-embed-text (Ollama) |
| Indexing | None | FAISS | None (pairwise matrix) |
| Clustering | Hierarchical Agglomerative | HDBSCAN | Union-Find |
| LLM Validation | Merge only | Confidence thresholds | Per-candidate validation |
| Threshold | 0.18 distance (~0.85 cosine) | 0.82/0.70 cosine | 0.72 cosine |
| Parallelization | None | None | Multi-endpoint support |
| Provenance | Implicit | Metadata | Inline `> **SOURCES**:` |
| Originals | Deleted | Kept | N/A (rewrites file) |
| Transitive Merge | Implicit (clustering) | Implicit (clustering) | **Explicit (Union-Find)** |

---

## Strengths

✅ **Conservative threshold** (0.72) reduces false negatives  
✅ **LLM validation** eliminates false positives  
✅ **Union-Find** handles transitive merges correctly (A≈B, B≈C → merge all three)  
✅ **Parallel LLM** support for speed  
✅ **Provenance tracking** (inline sources)  
✅ **Simple dependencies** (numpy, requests)  
✅ **Tunable threshold** via CLI  
✅ **Test suite included**  

## Weaknesses

❌ Pairwise matrix is O(n²) for similarity computation (but n=15-20 per file, so fine)  
❌ No separate review queue (LLM decides, no human checkpoint)  
❌ Requires both nomic-embed-text and qwen models in Ollama  

---

## Timeline Estimate

For 300 files (vision.md + detail.md) × ~15-20 blocks each:
- Parsing: ~5 minutes
- Embedding: ~1-2 hours
- Similarity matrix: ~5 minutes
- LLM validation: ~1-2 hours (parallelizable)
- **Total: 2-4 hours**

With 4 parallel Ollama instances: **1-2 hours**

---

**Status**: Complete implementation provided (semantic_dedup.py + test_semantic_dedup.py), ready for adoption or comparison.
