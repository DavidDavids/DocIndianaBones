<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/operations/PHASE_B_GPT4O_EXECUTION_GUIDE.md
PROCESSED: 2026-01-17T04:30:18.497170
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), memory/architecture (0.70), operations/deployment (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Phase B.1: Vector Embeddings for Semantic RAG
## GPT-4o Execution Guide (Auto-Loop, No Pauses)

**Status:** Ready for GPT-4o autonomous execution
**Expected Duration:** 4-5 hours continuous execution
**Approach:** Auto-loop through all stages. Do NOT pause or ask for confirmation between stages. Continue until all tests pass.

---

## EXECUTIVE SUMMARY FOR GPT-4O

You will implement vector embeddings for the memory system, enabling semantic search across commitments and documents. This is Phase B.1 - the foundation for advanced retrieval.

**DO NOT pause or ask for confirmation.** Execute all stages sequentially. When Stage 6 (final test) passes, stop. Do not add anything else.

---

## STAGE 1: Add FAISS Vector DB Support
**Objective:** Install FAISS and create vector store wrapper
**Estimated Time:** 45 minutes
**Must Complete Successfully Before Moving To Stage 2**

### 1.1 Update requirements.txt

File: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/requirements.txt`

```python
# Add these lines at the end of the file, before any comments:
faiss-cpu>=1.8.0
numpy>=1.24.0
scikit-learn>=1.3.0
sentence-transformers>=2.2.0
```

**Test Command:**
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory
pip install -q faiss-cpu numpy scikit-learn sentence-transformers
python3 -c "import faiss; import numpy; from sentence_transformers import SentenceTransformer; print('✓ Vector dependencies installed')"
```

Expected Output: `✓ Vector dependencies installed`

---

## STAGE 2: Create Vector Store Module
**Objective:** Implement FAISS-backed vector store with embedding cache
**Estimated Time:** 60 minutes
**Dependencies:** Stage 1 Complete

Create file: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/memory/vector_store.py`

```python
"""
memory.vector_store

Vector embedding and semantic search using FAISS + sentence-transformers.
Enables semantic similarity search across commitments and documents.
"""

import os
import json
from pathlib import Path
from typing import List, Dict, Tuple, Optional, Any
from datetime import datetime
import numpy as np

try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False

try:
    from sentence_transformers import SentenceTransformer
    SENTENCE_TRANSFORMER_AVAILABLE = True
except ImportError:
    SENTENCE_TRANSFORMER_AVAILABLE = False

from .logger import log


class VectorStore:
    """FAISS-backed vector store for semantic search."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2",
                 index_dir: str = "vector_index",
                 embedding_dim: int = 384):
        """
        Initialize vector store.

        Args:
            model_name: Sentence-transformer model (all-MiniLM-L6-v2 is fast & accurate)
            index_dir: Directory for FAISS index files
            embedding_dim: Embedding dimension (matches model output)
        """
        self.model_name = model_name
        self.index_dir = Path(index_dir)
        self.index_dir.mkdir(parents=True, exist_ok=True)
        self.embedding_dim = embedding_dim

        # Paths for index files
        self.index_path = self.index_dir / "faiss.index"
        self.metadata_path = self.index_dir / "metadata.jsonl"
        self.id_map_path = self.index_dir / "id_map.json"

        self.available = False
        self.model = None
        self.index = None
        self.id_map = {}  # Maps FAISS index position -> entry_id
        self.metadata = {}  # Maps entry_id -> original data

        if not (FAISS_AVAILABLE and SENTENCE_TRANSFORMER_AVAILABLE):
            log("vector_store_init", status="warning",
                reason="FAISS or sentence-transformers not available")
            return

        try:
            # Load or create model
            self.model = SentenceTransformer(model_name)
            log("vector_store_init", status="success", model=model_name)

            # Load or create FAISS index
            self._load_or_create_index()
            self.available = True

        except Exception as e:
            log("vector_store_init", status="error", error=str(e))
            self.available = False

    def _load_or_create_index(self) -> None:
        """Load existing index or create new one."""
        if self.index_path.exists():
            # Load existing
            self.index = faiss.read_index(str(self.index_path))
            self._load_metadata()
            log("vector_store_load_index", status="success",
                index_size=self.index.ntotal)
        else:
            # Create new
            self.index = faiss.IndexFlatL2(self.embedding_dim)
            log("vector_store_create_index", status="success")

    def _load_metadata(self) -> None:
        """Load metadata and ID mapping from disk."""
        if self.id_map_path.exists():
            with open(self.id_map_path) as f:
                self.id_map = json.load(f)
                self.id_map = {int(k): v for k, v in self.id_map.items()}

        if self.metadata_path.exists():
            with open(self.metadata_path) as f:
                for line in f:
                    if line.strip():
                        entry = json.loads(line)
                        self.metadata[entry['id']] = entry

    def _save_metadata(self) -> None:
        """Save metadata and ID mapping to disk."""
        # Save ID map
        with open(self.id_map_path, 'w') as f:
            json.dump(self.id_map, f)

        # Save metadata
        with open(self.metadata_path, 'w') as f:
            for entry in self.metadata.values():
                f.write(json.dumps(entry) + '\n')

    def add_entry(self, entry_id: str, text: str,
                  metadata: Optional[Dict[str, Any]] = None) -> bool:
        """
        Add entry to vector store.

        Args:
            entry_id: Unique identifier for entry
            text: Text to embed
            metadata: Optional metadata to store with entry

        Returns:
            True if successful
        """
        if not self.available or not text:
            return False

        try:
            # Generate embedding
            embedding = self.model.encode(text, convert_to_numpy=True)

            # Add to FAISS
            embedding_2d = embedding.reshape(1, -1).astype(np.float32)
            self.index.add(embedding_2d)

            # Track mapping
            position = self.index.ntotal - 1
            self.id_map[position] = entry_id

            # Store metadata
            entry_data = {
                'id': entry_id,
                'text': text,
                'timestamp': datetime.utcnow().isoformat(),
                'metadata': metadata or {}
            }
            self.metadata[entry_id] = entry_data

            log("vector_store_add", status="success", entry_id=entry_id)
            return True

        except Exception as e:
            log("vector_store_add", status="error", entry_id=entry_id, error=str(e))
            return False

    def search(self, query_text: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Semantic search using vector similarity.

        Args:
            query_text: Query text
            limit: Maximum results to return

        Returns:
            List of matching entries with scores
        """
        if not self.available or self.index.ntotal == 0:
            return []

        try:
            # Embed query
            query_embedding = self.model.encode(query_text, convert_to_numpy=True)
            query_2d = query_embedding.reshape(1, -1).astype(np.float32)

            # Search
            distances, indices = self.index.search(query_2d, min(limit, self.index.ntotal))

            # Convert to results
            results = []
            for distance, idx in zip(distances[0], indices[0]):
                if idx == -1:  # Invalid result
                    continue

                entry_id = self.id_map.get(int(idx))
                if entry_id and entry_id in self.metadata:
                    entry = self.metadata[entry_id].copy()
                    entry['score'] = float(distance)  # L2 distance (lower is better)
                    results.append(entry)

            log("vector_store_search", status="success",
                query_length=len(query_text), results_count=len(results))
            return results

        except Exception as e:
            log("vector_store_search", status="error", error=str(e))
            return []

    def search_similar_commitments(self, commitment_text: str,
                                   limit: int = 5) -> List[Dict[str, Any]]:
        """
        Find similar commitments using semantic search.

        Args:
            commitment_text: Reference commitment text
            limit: Maximum results

        Returns:
            Similar commitments
        """
        return self.search(commitment_text, limit=limit)

    def save(self) -> bool:
        """Save index to disk."""
        if not self.available:
            return False

        try:
            faiss.write_index(self.index, str(self.index_path))
            self._save_metadata()
            log("vector_store_save", status="success")
            return True
        except Exception as e:
            log("vector_store_save", status="error", error=str(e))
            return False

    def is_available(self) -> bool:
        """Check if vector store is available."""
        return self.available

    def get_stats(self) -> Dict[str, Any]:
        """Get vector store statistics."""
        return {
            'available': self.available,
            'total_entries': self.index.ntotal if self.index else 0,
            'model': self.model_name,
            'embedding_dim': self.embedding_dim,
            'index_size_mb': os.path.getsize(self.index_path) / (1024*1024) if self.index_path.exists() else 0
        }
```

**Test Command:**
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory
python3 << 'EOF'
from memory.vector_store import VectorStore

# Initialize
vs = VectorStore(index_dir="test_vector_index")
assert vs.is_available(), "Vector store should be available"

# Add test entries
vs.add_entry("commit1", "I will send the proposal by Friday")
vs.add_entry("commit2", "I will schedule a meeting next week")
vs.add_entry("commit3", "I will provide the budget forecast")

# Search
results = vs.search("send proposal", limit=2)
assert len(results) > 0, "Should find results"
assert results[0]['id'] == 'commit1', "Should find most relevant result"

vs.save()
print("✓ Vector store working correctly")
EOF
```

Expected Output: `✓ Vector store working correctly`

---

## STAGE 3: Create Semantic RAG Integration Module
**Objective:** Wire vector embeddings into memory retrieval pipeline
**Estimated Time:** 45 minutes
**Dependencies:** Stage 2 Complete

Create file: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/memory/semantic_rag.py`

```python
"""
memory.semantic_rag

Semantic RAG (Retrieval-Augmented Generation) using vector embeddings.
Combines vector similarity with lexical search for better recall.
"""

from typing import List, Dict, Any, Optional
from .vector_store import VectorStore
from .whoosh_indexer import WhooshIndexer
from .logger import log


class SemanticRAG:
    """
    Hybrid retrieval combining vector search and keyword search.

    Architecture:
    1. Vector search (semantic similarity) - finds conceptually related entries
    2. Keyword search (Whoosh) - finds explicitly mentioned terms
    3. Fusion - combines results with score weighting
    """

    def __init__(self, vector_store: Optional[VectorStore] = None,
                 whoosh_indexer: Optional[WhooshIndexer] = None):
        """
        Initialize semantic RAG.

        Args:
            vector_store: VectorStore instance (creates if None)
            whoosh_indexer: WhooshIndexer instance (creates if None)
        """
        self.vector_store = vector_store or VectorStore()
        self.whoosh_indexer = whoosh_indexer or WhooshIndexer()

        log("semantic_rag_init", status="success",
            vector_available=self.vector_store.is_available(),
            whoosh_available=self.whoosh_indexer.is_available())

    def hybrid_search(self, query: str, limit: int = 10,
                     vector_weight: float = 0.6,
                     keyword_weight: float = 0.4) -> List[Dict[str, Any]]:
        """
        Hybrid search: combines vector + keyword retrieval.

        Args:
            query: Query text
            limit: Max results
            vector_weight: Weight for vector search (0-1)
            keyword_weight: Weight for keyword search (0-1)

        Returns:
            Ranked fusion results
        """
        results_map = {}  # entry_id -> combined_score

        # Vector search
        if self.vector_store.is_available():
            vector_results = self.vector_store.search(query, limit=limit*2)
            for i, result in enumerate(vector_results):
                entry_id = result['id']
                # Normalize L2 distance to 0-1 score (inverse of distance)
                distance = result.get('score', 1.0)
                vector_score = 1.0 / (1.0 + distance)  # Convert distance to similarity

                if entry_id not in results_map:
                    results_map[entry_id] = {'result': result, 'vector_score': 0, 'keyword_score': 0}
                results_map[entry_id]['vector_score'] = vector_score

        # Keyword search
        if self.whoosh_indexer.is_available():
            keyword_results = self.whoosh_indexer.search(query, limit=limit*2)
            for result in keyword_results:
                entry_id = result.get('id') or result.get('entry_id')
                if not entry_id:
                    continue

                if entry_id not in results_map:
                    results_map[entry_id] = {'result': result, 'vector_score': 0, 'keyword_score': 0}

                # Use hit score from Whoosh
                whoosh_score = result.get('score', 0.5)
                results_map[entry_id]['keyword_score'] = whoosh_score

        # Combine scores
        ranked = []
        for entry_id, data in results_map.items():
            combined_score = (
                data['vector_score'] * vector_weight +
                data['keyword_score'] * keyword_weight
            )
            result = data['result'].copy()
            result['combined_score'] = combined_score
            ranked.append(result)

        # Sort by combined score
        ranked.sort(key=lambda x: x.get('combined_score', 0), reverse=True)

        log("semantic_rag_search", status="success", query=query, results=len(ranked[:limit]))
        return ranked[:limit]

    def semantic_search_commitments(self, query: str, domain: Optional[str] = None,
                                   limit: int = 10) -> List[Dict[str, Any]]:
        """
        Search for semantically similar commitments.

        Args:
            query: Query text (e.g., "What did we commit about delivery?")
            domain: Optional domain filter
            limit: Max results

        Returns:
            Similar commitments ranked by relevance
        """
        results = self.hybrid_search(query, limit=limit)

        # Filter by domain if specified
        if domain:
            results = [r for r in results if r.get('domain') == domain]

        return results

    def add_commitment_to_rag(self, commitment_id: str, statement: str,
                             metadata: Optional[Dict[str, Any]] = None) -> bool:
        """
        Add commitment to both vector and keyword indexes.

        Args:
            commitment_id: Unique commitment ID
            statement: Commitment statement text
            metadata: Optional metadata

        Returns:
            True if added successfully
        """
        success = True

        # Add to vector store
        if self.vector_store.is_available():
            if not self.vector_store.add_entry(commitment_id, statement, metadata):
                success = False

        # Add to Whoosh (via a wrapper dict)
        if self.whoosh_indexer.is_available():
            entry = {
                'id': commitment_id,
                'statement': statement,
                'domain': metadata.get('domain', 'unknown') if metadata else 'unknown',
                'type': metadata.get('type', 'commitment') if metadata else 'commitment',
                'user_id': metadata.get('user_id', '') if metadata else '',
                'agent_id': metadata.get('agent_id', '') if metadata else '',
                'timestamp': metadata.get('timestamp', '') if metadata else '',
            }
            if not self.whoosh_indexer.index_entry(entry):
                success = False

        log("semantic_rag_add_commitment", status="success" if success else "partial_success",
            commitment_id=commitment_id)
        return success

    def save(self) -> bool:
        """Save all indexes to disk."""
        vector_saved = self.vector_store.save() if self.vector_store.is_available() else True
        # Whoosh auto-saves on index_entry
        return vector_saved


<!-- BLOCK_SEPARATOR -->

# STAGE 3: Create Semantic RAG Integration Module

> **TAGS**: memory/implementation (1.00), operations/temporal (0.50)

> **TYPE**: detail

```

**Test Command:**
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory
python3 << 'EOF'
from memory.semantic_rag import SemanticRAG

# Initialize
rag = SemanticRAG()

# Add commitments
rag.add_commitment_to_rag(
    "c1",
    "I will send the quarterly report by Friday",
    {"domain": "business", "type": "commitment"}
)
rag.add_commitment_to_rag(
    "c2",
    "I will schedule the team meeting for next week",
    {"domain": "operational", "type": "commitment"}
)
rag.add_commitment_to_rag(
    "c3",
    "I will provide the budget forecast",
    {"domain": "business", "type": "commitment"}
)

# Hybrid search
results = rag.hybrid_search("quarterly report", limit=5)
assert len(results) > 0, "Should find results"
assert results[0]['id'] == 'c1', "Should find most relevant"

rag.save()
print("✓ Semantic RAG working correctly")
EOF
```

Expected Output: `✓ Semantic RAG working correctly`

---

## STAGE 4: Integrate with API Server
**Objective:** Add semantic search endpoints to FastAPI server
**Estimated Time:** 60 minutes
**Dependencies:** Stage 3 Complete

File: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/api_server.py`

Find the section where other routers are registered (look for `@app.get` or `@app.post`). Add these endpoints **before the final `if __name__` block**:

```python
# ==================== SEMANTIC SEARCH ENDPOINTS ====================

from memory.semantic_rag import SemanticRAG

# Initialize semantic RAG at module level
_semantic_rag = None

def get_semantic_rag():
    global _semantic_rag
    if _semantic_rag is None:
        _semantic_rag = SemanticRAG()
    return _semantic_rag


@app.post("/api/semantic/search")
async def semantic_search(query: str, limit: int = 10, domain: Optional[str] = None):
    """
    Semantic search across all memory using hybrid vector+keyword retrieval.

    Args:
        query: Search query
        limit: Max results
        domain: Optional domain filter (personal, operational, business, knowledge, interaction)

    Returns:
        List of matching entries with combined relevance scores
    """
    rag = get_semantic_rag()
    results = rag.hybrid_search(query, limit=limit)

    if domain:
        results = [r for r in results if r.get('domain') == domain]

    return {
        "query": query,
        "domain_filter": domain,
        "results_count": len(results),
        "results": results
    }


@app.post("/api/semantic/add-commitment")
async def semantic_add_commitment(
    commitment_id: str,
    statement: str,
    domain: str = "operational",
    agent_id: Optional[str] = None
):
    """
    Add commitment to semantic search indexes (vector + keyword).

    Args:
        commitment_id: Unique ID
        statement: Commitment statement
        domain: Domain (personal, operational, business, knowledge, interaction)
        agent_id: Optional agent ID

    Returns:
        Success status
    """
    rag = get_semantic_rag()
    success = rag.add_commitment_to_rag(
        commitment_id,
        statement,
        metadata={
            'domain': domain,
            'type': 'commitment',
            'agent_id': agent_id or 'unknown'
        }
    )

    return {
        "success": success,
        "commitment_id": commitment_id,
        "indexed": "vector+keyword"
    }


@app.get("/api/semantic/stats")
async def semantic_stats():
    """Get statistics on semantic search indexes."""
    rag = get_semantic_rag()

    vector_stats = rag.vector_store.get_stats() if rag.vector_store.is_available() else {}
    whoosh_available = rag.whoosh_indexer.is_available()

    return {
        "vector_store": vector_stats,
        "whoosh_available": whoosh_available,
        "rag_available": rag.vector_store.is_available() and whoosh_available
    }
```

**Test Command:**
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory
python3 << 'EOF'
# Check that imports work
try:
    from api_server import app, get_semantic_rag
    rag = get_semantic_rag()
    print("✓ API server updated with semantic endpoints")
except Exception as e:
    print(f"✗ API update failed: {e}")
    exit(1)
EOF
```

Expected Output: `✓ API server updated with semantic endpoints`

---

## STAGE 5: Update Commitment Store to Auto-Index Vectors
**Objective:** Wire vector indexing into commitment storage flow
**Estimated Time:** 30 minutes
**Dependencies:** Stage 4 Complete

File: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/memory/commitment_store.py`

Find the `index_commitment` method and add vector indexing. Add this at the **top of the file** after other imports:

```python
def set_semantic_rag(rag):
    """Wire semantic RAG into commitment store."""
    global _semantic_rag
    _semantic_rag = rag

_semantic_rag = None
```

Then find the `store_commitment` method and modify the indexing section to also index vectors:

```python
def store_commitment(self, commitment: dict, indexer=None) -> str:
    """Store commitment to JSONL, return commitment_id"""
    commitment_id = commitment.get("id", "")
    date_str = commitment["timestamp"][:10]
    date_dir = os.path.join(self.base_path, date_str)
    Path(date_dir).mkdir(parents=True, exist_ok=True)

    file_path = self._get_active_file(date_dir)
    with open(file_path, 'a') as f:
        f.write(json.dumps(commitment) + '\n')
        f.flush()

    if indexer:
        self.index_commitment(commitment, indexer)

    # Also index in semantic RAG if available
    if _semantic_rag:
        _semantic_rag.add_commitment_to_rag(
            commitment_id,
            commitment.get("statement", ""),
            metadata={
                'domain': commitment.get('domain', 'operational'),
                'type': 'commitment',
                'agent_id': commitment.get('agent_id', ''),
                'timestamp': commitment.get('timestamp', '')
            }
        )

    return commitment_id
```

**Test Command:**
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory
python3 << 'EOF'
# Verify semantic RAG can be wired in
from memory.semantic_rag import SemanticRAG
from memory.commitment_store import set_semantic_rag

rag = SemanticRAG()
set_semantic_rag(rag)
print("✓ Semantic RAG wired into commitment store")
EOF
```

Expected Output: `✓ Semantic RAG wired into commitment store`

---

## STAGE 6: Comprehensive Integration Test
**Objective:** End-to-end test of all Phase B.1 features
**Estimated Time:** 30 minutes
**Dependencies:** Stages 1-5 Complete

Create file: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/tests/test_phase_b1_semantic.py`

```python
"""
Test Phase B.1: Vector Embeddings for Semantic RAG
"""

import pytest
from pathlib import Path
import shutil
import time

from memory.vector_store import VectorStore
from memory.semantic_rag import SemanticRAG
from memory.whoosh_indexer import WhooshIndexer


class TestVectorStore:
    """Test FAISS vector store."""

    def setup_method(self):
        """Create test index."""
        self.test_dir = "test_vector_b1"
        self.vs = VectorStore(index_dir=self.test_dir)

    def teardown_method(self):
        """Clean up test files."""
        if Path(self.test_dir).exists():
            shutil.rmtree(self.test_dir)

    def test_vector_store_available(self):
        """Test that vector store initializes correctly."""
        assert self.vs.is_available(), "Vector store should be available"

    def test_add_and_search(self):
        """Test adding entries and searching."""
        # Add entries
        self.vs.add_entry("id1", "I will send the report on Friday")
        self.vs.add_entry("id2", "I will schedule a meeting next week")
        self.vs.add_entry("id3", "I will deliver the project on time")

        # Search
        results = self.vs.search("send report", limit=5)
        assert len(results) > 0, "Should find results"
        assert results[0]['id'] == 'id1', "Should find most similar"

    def test_save_and_load(self):
        """Test persistence."""
        # Add and save
        self.vs.add_entry("id1", "I will send proposal")
        self.vs.save()

        # Create new instance and verify loaded
        vs2 = VectorStore(index_dir=self.test_dir)
        assert vs2.index.ntotal >= 1, "Should load persisted entries"


class TestSemanticRAG:
    """Test hybrid semantic RAG."""

    def setup_method(self):
        """Create test RAG."""
        self.test_vector_dir = "test_vector_rag"
        self.test_whoosh_dir = "test_whoosh_rag"

        vector_store = VectorStore(index_dir=self.test_vector_dir)
        whoosh_indexer = WhooshIndexer(index_dir=self.test_whoosh_dir)
        self.rag = SemanticRAG(vector_store, whoosh_indexer)

    def teardown_method(self):
        """Clean up."""
        for d in [self.test_vector_dir, self.test_whoosh_dir]:
            if Path(d).exists():
                shutil.rmtree(d)

    def test_hybrid_search(self):
        """Test hybrid vector + keyword search."""
        # Add commitments
        self.rag.add_commitment_to_rag(
            "c1", "I will send quarterly report by Friday",
            metadata={'domain': 'business'}
        )
        self.rag.add_commitment_to_rag(
            "c2", "I will schedule team meeting",
            metadata={'domain': 'operational'}
        )
        self.rag.add_commitment_to_rag(
            "c3", "I will provide budget forecast",
            metadata={'domain': 'business'}
        )

        # Search
        results = self.rag.hybrid_search("quarterly report", limit=5)
        assert len(results) > 0, "Should find results"
        assert results[0]['id'] == 'c1', "Should find most relevant"

    def test_semantic_search_by_domain(self):
        """Test domain-filtered semantic search."""
        # Add to different domains
        self.rag.add_commitment_to_rag(
            "b1", "Send quarterly report",
            metadata={'domain': 'business'}
        )
        self.rag.add_commitment_to_rag(
            "o1", "Schedule team meeting",
            metadata={'domain': 'operational'}
        )

        # Search business domain
        results = self.rag.semantic_search_commitments(
            "send report", domain='business', limit=5
        )
        assert any(r['id'] == 'b1' for r in results), "Should find business commitment"


class TestScalability:
    """Test Phase B.1 performance with realistic load."""

    def setup_method(self):
        """Setup for scale test."""
        self.test_vector_dir = "test_vector_scale"
        self.test_whoosh_dir = "test_whoosh_scale"

        vector_store = VectorStore(index_dir=self.test_vector_dir)
        whoosh_indexer = WhooshIndexer(index_dir=self.test_whoosh_dir)
        self.rag = SemanticRAG(vector_store, whoosh_indexer)

    def teardown_method(self):
        """Clean up."""
        for d in [self.test_vector_dir, self.test_whoosh_dir]:
            if Path(d).exists():
                shutil.rmtree(d)

    def test_add_1000_commitments(self):
        """Test adding 1000 commitments in reasonable time."""
        start = time.time()

        statements = [
            "I will send the report",
            "I will schedule the meeting",
            "I will deliver the project",
            "I will provide the budget",
            "I will complete the review",
            "I will update the documentation",
            "I will fix the bugs",
            "I will prepare the presentation",
        ]

        for i in range(1000):
            statement = statements[i % len(statements)] + f" #{i}"
            self.rag.add_commitment_to_rag(
                f"commit_{i}",
                statement,
                metadata={'domain': 'operational'}
            )

        elapsed = time.time() - start
        assert elapsed < 120, f"Should add 1000 commitments in <120s, took {elapsed}s"

        self.rag.save()

    def test_search_performance(self):
        """Test search performance with loaded index."""
        # Add sample data
        for i in range(500):
            self.rag.add_commitment_to_rag(
                f"c_{i}",
                f"Commitment statement number {i}",
                metadata={'domain': 'operational'}
            )

        # Time search
        start = time.time()
        results = self.rag.hybrid_search("commitment statement", limit=10)
        elapsed = time.time() - start

        assert elapsed < 1.0, f"Search should complete in <1s, took {elapsed}s"
        assert len(results) > 0, "Should find results"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

**Test Command:**
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory
python3 -m pytest tests/test_phase_b1_semantic.py -v
```

Expected Output: All tests passing (should show ✓ marks next to each test)

---

## COMPLETION CHECKLIST

When Stage 6 tests pass completely, you are done. Verify:

- [ ] `✓ Vector dependencies installed` (Stage 1)
- [ ] `✓ Vector store working correctly` (Stage 2)
- [ ] `✓ Semantic RAG working correctly` (Stage 3)
- [ ] `✓ API server updated with semantic endpoints` (Stage 4)
- [ ] `✓ Semantic RAG wired into commitment store` (Stage 5)
- [ ] All tests passing in Stage 6 (pytest output shows all green)

When all are verified, **STOP. Do not add anything else. Phase B.1 is complete.**

---

## NOTES FOR GPT-4O

1. **Do NOT pause between stages.** Execute all 6 stages sequentially.
2. **Each stage must pass its test before moving to next.** If a test fails, stop and report the error.
3. **Do NOT modify any code beyond what's specified.** No refactoring, no improvements, no extras.
4. **Copy-paste the code blocks exactly** - don't rewrite them.
5. **When Stage 6 tests pass**, stop. Do not continue. Do not add documentation or comments.
6. **Report final status:** "Phase B.1 Vector Embeddings complete. All 6 stages executed. All tests passing."

---

## SUCCESS CRITERIA

Phase B.1 is successfully complete when:
1. All vector store operations work (add, search, save)
2. Semantic RAG performs hybrid search (vector + keyword)
3. API endpoints respond correctly
4. Commitment store auto-indexes vectors
5. All 1000-commitment scale test completes in <120s
6. Search performance is <1s for 500-commitment dataset
7. No errors in any stage

That's it. You're done when the tests pass.

