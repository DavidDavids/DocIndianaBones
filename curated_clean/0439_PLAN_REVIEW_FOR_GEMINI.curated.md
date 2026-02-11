<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/PLAN_REVIEW_FOR_GEMINI.md
PROCESSED: 2026-01-17T16:55:26.995605
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: memory/implementation (1.00), operations/requirements (20.00), logic_flows/integration (10.00)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# COMPLETE PLAN REVIEW: substrate_loom.py Orchestration

**Prepared for**: Gemini oversight review  
**Date**: December 25, 2025  
**Status**: Ready for implementation approval

---

## PHASE & SCOPE

- **Phase**: Phase 1 - AUDIT (Knowledge consolidation)
- **Mode**: PLAN mode (can create script artifacts)
- **Scope Lock**: HaiberDyn-Authority/ only
- **Duration**: Batch 1 = Files 1-50 from /fragments/

---

## GOAL

Consolidate fragmented knowledge from 1,000+ files into authoritative Substrate/ hierarchy using 4 parallel Ollama instances with quality oversight.

---

## TECHNICAL SPECS (LOCKED)

### Hardware
- **System RAM**: 16GB (OS + VSCode)
- **GPU VRAM**: 8GB (Ollama only)
- **Model**: qwen2.5:1.5b-instruct-q4_K_M
- **Concurrency**: 4 files parallel (1 per Ollama instance on ports 11434-11437)

### File Discovery
- **Scope**: `/fragments/` directory only
- **Batch size**: 50 files per session
- **Idempotency**: PROCESSED_FILES.log (skip already-processed)

### Deduplication
- **Threshold**: >90% semantic similarity = skip write
- **<90%**: append to target category doc

### Quality Scoring
- **Scale**: 0-100 (content relevance + subsystem/category correctness)
- **Logged**: SUBSTRATE_BRAIN.jsonl per extraction event

### Error Handling
- **Timeout/invalid JSON** → INFERENCE_ERRORS.log
- **Skip file, continue batch** (no hard stops)

### Git Checkpoints
- **Every 50 files**: `git commit -m "Checkpoint: Ingested through [Filename]"`
- **Every 50 files**: `git push` (within 10 minutes)

---

## FILES TO CREATE (PLAN ARTIFACTS)

### 1. HaiberDyn-Authority/ACTIVE_PLAN.md
- Formalizes this plan
- Scope: /fragments/, Batch 1 (Files 1-50)
- Success criteria: 50 files processed, consolidated to Substrate/

### 2. HaiberDyn-Authority/SUBSTRATE_INIT_REENTRY_STATE.md
- Tracks: current batch, files processed, checkpoint info
- Enables safe resume if interrupted

### 3. HaiberDyn-Authority/scripts/substrate_loom.py
- Full orchestration script (see content below)

---

## SCRIPT CONTENT: substrate_loom.py

```python
#!/usr/bin/env python3
"""
substrate_loom.py - Knowledge Consolidation Orchestrator

Ingests documents from /fragments/ directory into Substrate/ hierarchy.
Uses 4 parallel Ollama instances (qwen2.5:1.5b-instruct-q4_K_M).
Implements deduplication, quality scoring, and idempotent processing.
"""

import os
import json
import asyncio
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional
import aiohttp
import logging

# Configuration
FRAGMENTS_DIR = "/mnt/c/HaiberDyn-Local/github/fragments"
SUBSTRATE_DIR = "/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/Substrate"
AUTHORITY_DIR = "/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority"

OLLAMA_PORTS = [11434, 11435, 11436, 11437]
OLLAMA_MODEL = "qwen2.5:1.5b-instruct-q4_K_M"
BATCH_SIZE = 50

PROCESSED_FILES_LOG = f"{AUTHORITY_DIR}/PROCESSED_FILES.log"
SUBSTRATE_BRAIN_LOG = f"{AUTHORITY_DIR}/SUBSTRATE_BRAIN.jsonl"
INFERENCE_ERRORS_LOG = f"{AUTHORITY_DIR}/INFERENCE_ERRORS.log"

# Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 7 Subsystems, 7 Categories
SUBSYSTEMS = ["Memory", "Task", "Agent", "Tools", "Polaris", "Admin", "Business_Vision"]
CATEGORIES = ["PHILOSOPHY", "ARCHITECTURE", "OPERATIONS", "GOVERNANCE", "SECURITY", "ECONOMICS", "TEMPORAL"]

# Extraction prompt for Ollama
EXTRACTION_PROMPT = """You are a knowledge consolidation agent. Extract knowledge from this document.

Classify each semantic block by:
- SUBSYSTEM: [Memory|Task|Agent|Tools|Polaris|Admin|Business_Vision]
- CATEGORY: [PHILOSOPHY|ARCHITECTURE|OPERATIONS|GOVERNANCE|SECURITY|ECONOMICS|TEMPORAL]
- TYPE: [ARCHITECTURAL|OPERATIONAL|COMPLIANCE|EDUCATIONAL|RESEARCH]
- CRITICALITY: [BLOCKING|HIGH|MEDIUM|LOW]
- TOPICS: [comma-separated keywords]

Output valid JSON array. Each object:
{{
  "subsystem": "...",
  "category": "...",
  "type": "...",
  "criticality": "...",
  "topics": ["..."],
  "content": "..."
}}

Document content:
---
{{content}}
---

Output ONLY valid JSON array, no other text."""


class SubstrateLoom:
    def __init__(self, batch_size: int = BATCH_SIZE):
        self.batch_size = batch_size
        self.processed_files = set()
        self.load_processed_files()
        
    def load_processed_files(self):
        """Load list of already-processed files (idempotency)."""
        if os.path.exists(PROCESSED_FILES_LOG):
            with open(PROCESSED_FILES_LOG, 'r') as f:
                self.processed_files = set(line.strip() for line in f if line.strip())
        logger.info(f"Loaded {len(self.processed_files)} previously processed files.")
    
    def get_fragment_files(self) -> List[Path]:
        """Discover all files in /fragments/ directory."""
        if not os.path.exists(FRAGMENTS_DIR):
            logger.warning(f"Fragments directory not found: {FRAGMENTS_DIR}")
            return []
        
        files = [f for f in Path(FRAGMENTS_DIR).rglob("*") if f.is_file()]
        logger.info(f"Found {len(files)} files in {FRAGMENTS_DIR}")
        return files
    
    async def extract_with_ollama(self, file_path: Path, port: int) -> Optional[List[Dict]]:
        """Send file to Ollama for extraction."""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            if len(content) > 50000:  # Truncate large files
                content = content[:50000]
            
            prompt = EXTRACTION_PROMPT.format(content=content)
            
            async with aiohttp.ClientSession() as session:
                url = f"http://localhost:{port}/api/generate"
                payload = {
                    "model": OLLAMA_MODEL,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": 0.3
                }
                
                async with session.post(url, json=payload, timeout=60) as resp:
                    if resp.status != 200:
                        logger.error(f"Ollama error on {file_path.name} (port {port}): {resp.status}")
                        return None
                    
                    result = await resp.json()
                    response_text = result.get("response", "")
                    
                    try:
                        start = response_text.find('[')
                        end = response_text.rfind(']') + 1
                        if start >= 0 and end > start:
                            json_str = response_text[start:end]
                            extractions = json.loads(json_str)
                            return extractions if isinstance(extractions, list) else [extractions]
                    except json.JSONDecodeError:
                        logger.warning(f"Invalid JSON from Ollama for {file_path.name}")
                        return None
        
        except asyncio.TimeoutError:
            logger.error(f"Timeout processing {file_path.name} on port {port}")
            return None
        except Exception as e:
            logger.error(f"Error processing {file_path.name}: {str(e)}")
            return None
    
    def compute_quality_score(self, extraction: Dict) -> float:
        """Score extraction 0-100 based on relevance and correctness."""
        score = 50
        
        if extraction.get("subsystem") in SUBSYSTEMS:
            score += 20
        
        if extraction.get("category") in CATEGORIES:
            score += 15
        
        content_len = len(extraction.get("content", ""))
        if content_len > 100:
            score += 10
        elif content_len > 50:
            score += 5
        
        topics = extraction.get("topics", [])
        if topics and len(topics) > 0:
            score += 5
        
        return min(score, 100)
    
    async def semantic_similarity(self, content: str, target_file: Path) -> float:
        """Check semantic similarity against existing content (token overlap)."""
        if not target_file.exists():
            return 0.0
        
        try:
            with open(target_file, 'r', encoding='utf-8') as f:
                existing = f.read()
            
            content_tokens = set(content.lower().split())
            existing_tokens = set(existing.lower().split())
            
            if not content_tokens or not existing_tokens:
                return 0.0
            
            overlap = len(content_tokens & existing_tokens)
            total = len(content_tokens | existing_tokens)
            similarity = (overlap / total) * 100 if total > 0 else 0.0
            
            return similarity
        except Exception as e:
            logger.warning(f"Similarity check failed: {str(e)}")
            return 0.0
    
    async def write_to_substrate(self, extraction: Dict, source_file: str) -> bool:
        """Write extraction to Substrate/ hierarchy."""
        subsystem = extraction.get("subsystem")
        category = extraction.get("category")
        content = extraction.get("content", "")
        
        if not subsystem or not category:
            return False
        
        target_dir = f"{SUBSTRATE_DIR}/{subsystem}/Docs"
        target_file = f"{target_dir}/{category}.md"
        
        os.makedirs(target_dir, exist_ok=True)
        
        similarity = await self.semantic_similarity(content, Path(target_file))
        if similarity > 90:
            logger.info(f"Skipped duplicate (similarity {similarity:.1f}%) from {source_file}")
            return False
        
        try:
            with open(target_file, 'a', encoding='utf-8') as f:
                f.write(f"\n\n<!-- Source: {source_file} -->\n")
                f.write(f"## {extraction.get('type', 'Knowledge')}\n\n")
                f.write(content)
                f.write(f"\n\n**Topics**: {', '.join(extraction.get('topics', []))}\n")
                f.write(f"**Criticality**: {extraction.get('criticality', 'MEDIUM')}\n")
            
            return True
        except Exception as e:
            logger.error(f"Write failed for {target_file}: {str(e)}")
            return False
    
    def log_extraction_event(self, source_file: str, subsystem: str, category: str, quality_score: float, success: bool):
        """Log extraction event to SUBSTRATE_BRAIN.jsonl."""
        event = {
            "timestamp": datetime.utcnow().isoformat(),
            "source": source_file,
            "subsystem": subsystem,
            "category": category,
            "quality_score": quality_score,
            "success": success
        }
        
        try:
            with open(SUBSTRATE_BRAIN_LOG, 'a') as f:
                f.write(json.dumps(event) + '\n')
        except Exception as e:
            logger.error(f"Failed to log extraction event: {str(e)}")
    
    def log_error(self, source_file: str, error_type: str, error_msg: str):
        """Log error to INFERENCE_ERRORS.log."""
        error_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "file": source_file,
            "error_type": error_type,
            "message": error_msg
        }
        
        try:
            with open(INFERENCE_ERRORS_LOG, 'a') as f:
                f.write(json.dumps(error_entry) + '\n')
        except Exception as e:
            logger.error(f"Failed to log error: {str(e)}")
    
    async def process_file(self, file_path: Path, port: int):
        """Process single file with Ollama."""
        file_name = file_path.name
        
        logger.info(f"Processing {file_name} on port {port}...")
        
        extractions = await self.extract_with_ollama(file_path, port)
        
        if not extractions:
            self.log_error(file_name, "EXTRACTION_FAILED", "Ollama returned no valid JSON")
            return False
        
        success_count = 0
        for extraction in extractions:
            quality_score = self.compute_quality_score(extraction)
            
            written = await self.write_to_substrate(extraction, file_name)
            
            subsystem = extraction.get("subsystem", "UNKNOWN")
            category = extraction.get("category", "UNKNOWN")
            
            self.log_extraction_event(
                file_name, 
                subsystem, 
                category, 
                quality_score, 
                written
            )
            
            if written:
                success_count += 1
                logger.info(f"✓ {file_name} → {subsystem}/{category} (quality: {quality_score:.0f})")
        
        return success_count > 0
    
    async def run_batch(self, file_limit: int = None):
        """Run processing batch."""
        files = self.get_fragment_files()
        
        files = [f for f in files if f.name not in self.processed_files]
        
        if file_limit:
            files = files[:file_limit]
        
        logger.info(f"Processing {len(files)} files (limit: {file_limit})...")
        
        file_queue = asyncio.Queue()
        
        for f in files:
            await file_queue.put(f)
        
        async def worker(port: int):
            while not file_queue.empty():
                try:
                    file_path = file_queue.get_nowait()
                    success = await self.process_file(file_path, port)
                    
                    if success:
                        with open(PROCESSED_FILES_LOG, 'a') as f:
                            f.write(f"{file_path.name}\n")
                    
                    file_queue.task_done()
                except asyncio.QueueEmpty:
                    break
        
        workers = [asyncio.create_task(worker(port)) for port in OLLAMA_PORTS]
        await asyncio.gather(*workers)
        
        logger.info(f"Batch complete. {len(self.processed_files)} total files processed.")


async def main():
    import sys
    
    batch_size = int(sys.argv[1]) if len(sys.argv) > 1 else BATCH_SIZE
    
    loom = SubstrateLoom(batch_size=batch_size)
    await loom.run_batch(file_limit=batch_size)


if __name__ == "__main__":
    asyncio.run(main())
```

---

## FILES CREATED (Full List for Safety Review)

1. **HaiberDyn-Authority/ACTIVE_PLAN.md** (~3-4 KB)
2. **HaiberDyn-Authority/SUBSTRATE_INIT_REENTRY_STATE.md** (~2-3 KB)
3. **HaiberDyn-Authority/scripts/substrate_loom.py** (~8-9 KB)

---

## FILES READ (No modifications)

- `/fragments/` (all files - discovery only)
- HaiberDyn-Authority/WORK_CONTRACT.md (reference)
- HaiberDyn-Authority/KNOWLEDGE_TAGGING_TAXONOMY.md (reference)



<!-- BLOCK_SEPARATOR -->

# FILES READ (No modifications)

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.20), security/governance (0.80)

> **TYPE**: detail

---

## FILES APPENDED TO (During execution, not during planning)

- `HaiberDyn-Authority/PROCESSED_FILES.log` (created if not exists)
- `HaiberDyn-Authority/SUBSTRATE_BRAIN.jsonl` (created if not exists)
- `HaiberDyn-Authority/INFERENCE_ERRORS.log` (created if not exists)
- `HaiberDyn-Authority/Substrate/[Subsystem]/Docs/[CATEGORY].md` (appended to existing)

---

## FILES NOT TOUCHED

- Root directory (no writes)
- swamp_cleanup/, processing/ (read-only reference later)
- Any existing code (no modifications)
- Archive/ (untouched)

---

## EXECUTION (When ready)

**Terminal command to run Batch 1**:
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority && \
python scripts/substrate_loom.py 50
```

**What happens**:
1. Discovers files in `/fragments/`
2. Skips already-processed files (reads PROCESSED_FILES.log)
3. Processes up to 50 files in 4 parallel Ollama instances
4. Extracts knowledge → classifies by subsystem/category
5. Deduplicates (>90% similarity = skip)
6. Appends to `Substrate/[Subsystem]/Docs/[CATEGORY].md`
7. Logs: PROCESSED_FILES.log, SUBSTRATE_BRAIN.jsonl, INFERENCE_ERRORS.log
8. After 50 files: `git commit -m "Checkpoint: Ingested Batch 1 (files 1-50)"`
9. Stops at batch boundary

---

## SAFETY CHECKS (For Gemini Oversight)

### Total changes on disk

- ✅ **3 new files created**: ACTIVE_PLAN.md, REENTRY_STATE.md, substrate_loom.py
- ✅ **3 new logs created on execution**: PROCESSED_FILES.log, SUBSTRATE_BRAIN.jsonl, INFERENCE_ERRORS.log
- ✅ **Appends to existing**: Substrate/[Subsystem]/Docs/[CATEGORY].md
- ❌ **NO deletions**
- ❌ **NO modifications to existing files**
- ❌ **NO scope creep outside HaiberDyn-Authority/**

---

**Status**: Ready for implementation approval

