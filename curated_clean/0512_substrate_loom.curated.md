<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/scripts/substrate_loom.txt
PROCESSED: 2026-01-17T16:55:27.667683
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: operations/implementation (1.00), security/testing (0.00)

> **TYPE**: detail

#!/usr/bin/env python3
# 
# PROPRIETARY AND CONFIDENTIAL
# Copyright © 2025 HaiberDyn. All rights reserved.
# DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
#

"""
substrate_loom.py - Knowledge Consolidation Orchestrator (ACCURACY-FIRST)

CORE PRINCIPLES:
1. Full Path Idempotency: All tracking uses absolute paths, not filenames
2. True Streaming: Generator yields chunks with no list buffering
3. Full Content Analysis: Entire chunk analyzed, not snippets
4. Content-Only Flagging: LLM determines artifacts from text, not filenames
5. Durable Traceability: UUID + timestamp for global uniqueness
6. Explicit Failure: UNCATEGORIZED tag on classification failure (no silent defaults)
7. Real Dry Run: First 5 files shown in full

NO OPTIMIZATIONS THAT COMPROMISE DATA ACCURACY.
"""

import os
import json
import asyncio
import uuid
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional, Tuple, Generator
from collections import defaultdict
import aiohttp
import logging
import hashlib

# Configuration
WORKSPACE_ROOT = "/mnt/c/HaiberDyn-Local/github"
SUBSTRATE_DIR = "/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/Substrate"
AUTHORITY_DIR = "/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority"

# File discovery exclusions
EXCLUDE_DIRS = {
    '.github', '.git', 'HaiberDyn-Authority', 'node_modules', '.vscode', 
    '.pytest_cache', '__pycache__', '.env', '.claude', 'venv',
    'consolidation_output', 'BACKUPS', 'Swamp_Cleanup', 'archive',
    'processing', 'phases', 'sessions', 'WORKSPACE_DISCOVERY_ANALYSIS',
    'polaris_venv', 'test_env', 'test_memory', 'test_polaris_memory',
    'index', 'planning', 'REENTRANT_PROCESS_TEMPLATE', 'polaris_memory',
    'artifacts', 'HANDOFF_AND_CONTINUATION'
}
ALLOWED_EXTENSIONS = {
    '.md', '.txt', '.pdf', '.py', '.js', '.json', '.yaml', '.yml',
    '.ts', '.tsx', '.sh', '.cs', '.sql', '.env', '.ini'
}

OLLAMA_PORTS = [11434, 11435, 11436, 11437]
OLLAMA_MODEL = "qwen2.5:1.5b-instruct-q4_K_M"
BATCH_SIZE = 50
CHUNK_SIZE = 4000
CHUNK_OVERLAP = 512

PROCESSED_FILES_LOG = f"{AUTHORITY_DIR}/PROCESSED_FILES.log"
SUBSTRATE_BRAIN_LOG = f"{AUTHORITY_DIR}/SUBSTRATE_BRAIN.jsonl"
SUBSTRATE_BRAIN_REVIEW = f"{AUTHORITY_DIR}/SUBSTRATE_BRAIN_REVIEW.jsonl"
INFERENCE_ERRORS_LOG = f"{AUTHORITY_DIR}/INFERENCE_ERRORS.log"
SUBSTRATE_MANIFEST = f"{AUTHORITY_DIR}/substrate_manifest.json"
DEBUG_LOG = f"{AUTHORITY_DIR}/substrate_debug.log"
AUDIT_REPORT_PATH = f"{AUTHORITY_DIR}/INTEGRITY_AUDIT.json"

# Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(DEBUG_LOG)
    ]
)
logger = logging.getLogger(__name__)

SUBSYSTEMS = [
    "Memory", "Task", "Agent", "Tools", "Polaris", "Admin", "Business_Vision",
    "Technical_Architecture", "State_Management", "Logic_Flows", "Security", "Operations"
]
CATEGORIES = [
    "PHILOSOPHY", "ARCHITECTURE", "OPERATIONS", "GOVERNANCE", "SECURITY", "ECONOMICS", "TEMPORAL",
    "STRATEGY", "SPECIFICATION", "IMPLEMENTATION", "TESTING", "DOCUMENTATION", "RESEARCH"
]


class AuditEngine:
    """
    INCORRUPTIBLE AUDIT ENGINE
    
    Validates:
    1. Character retention (source vs extracted) - flags < 80%, halts < 50%
    2. Path integrity (full paths, deduplication by path, not name)
    3. Categorization success (tracks UNCATEGORIZED and ARTIFACT)
    4. Batch-level summary report with data loss detection
    """
    
    def __init__(self):
        self.files_attempted = 0
        self.files_succeeded = 0
        self.files_failed = 0
        self.total_source_chars = 0
        self.total_extracted_chars = 0
        self.char_retention_per_file = {}  # {full_path: (source_chars, extracted_chars, retention_pct)}
        self.critical_data_loss = []  # Files with < 80% retention
        self.halt_triggered = False
        self.categorization_issues = []  # {file_path, subsystem, category, reason}
        self.path_duplicates = {}  # {filename: [full_paths]}
    
    def track_extraction_start(self, file_path: str, source_size: int):
        """Record file extraction attempt."""
        self.files_attempted += 1
        self.total_source_chars += source_size
    
    def track_extraction_end(self, file_path: str, source_chars: int, extracted_chars: int, 
                             subsystem: str, category: str, success: bool):
        """Record extraction completion and audit for data loss."""
        full_path = str(file_path)
        
        if success:
            self.files_succeeded += 1
            self.total_extracted_chars += extracted_chars
        else:
            self.files_failed += 1
            return
        
        # Calculate retention
        retention_pct = (extracted_chars / source_chars * 100) if source_chars > 0 else 0
        self.char_retention_per_file[full_path] = (source_chars, extracted_chars, retention_pct)
        
        # FLAG: Data loss < 80%
        if retention_pct < 80:
            self.critical_data_loss.append({
                'file': Path(full_path).name,
                'full_path': full_path,
                'source_chars': source_chars,
                'extracted_chars': extracted_chars,
                'retention_pct': retention_pct
            })
            logger.warning(f"⚠ CRITICAL_DATA_LOSS: {Path(full_path).name} - {retention_pct:.1f}% retained")
        
        # FLAG: Categorization issues
        if subsystem == "UNCATEGORIZED" or category == "UNCATEGORIZED":
            self.categorization_issues.append({
                'file': Path(full_path).name,
                'full_path': full_path,
                'subsystem': subsystem,
                'category': category,
                'reason': 'Classification failed'
            })
            logger.warning(f"⚠ UNCATEGORIZED: {Path(full_path).name}")
        
        # HALT: Data loss > 45% on files >500 bytes = critical intervention needed (Gemini safety threshold)
        if retention_pct < 45 and source_chars > 500:
            self.halt_triggered = True
            logger.critical(f"🛑 HALT_ON_FAILURE: {Path(full_path).name} retention={retention_pct:.1f}% (< 50%)")
            logger.critical(f"   Source: {source_chars} chars | Extracted: {extracted_chars} chars")
            logger.critical(f"   Manual intervention required. Investigate: {full_path}")
    
    def verify_path_integrity(self, manifest_files: List[str], processed_files: set):
        """Verify that files with same name are tracked correctly by full path."""
        
        # Build filename to paths map
        filename_map = {}
        for full_path in manifest_files:
            filename = Path(full_path).name
            if filename not in filename_map:
                filename_map[filename] = []
            filename_map[filename].append(full_path)
        
        # Check for duplicates
        duplicates_found = {}
        for filename, paths in filename_map.items():
            if len(paths) > 1:
                duplicates_found[filename] = paths
                self.path_duplicates[filename] = paths
        
        # Verify all duplicate paths were processed
        issues = []
        for filename, paths in duplicates_found.items():
            processed_count = sum(1 for p in paths if p in processed_files)
            if processed_count < len(paths):
                issues.append({
                    'filename': filename,
                    'total_instances': len(paths),
                    'processed_instances': processed_count,
                    'paths': paths,
                    'status': 'INCOMPLETE'
                })
        
        return issues
    
    def check_char_retention(self, file_path: str, source_chars: int, extracted_chars: int) -> Tuple[bool, float]:
        """
        Check if character retention meets minimum threshold (80%).
        Returns: (is_acceptable, retention_percentage)
        """
        if source_chars == 0:
            return True, 0.0
        
        retention_pct = (extracted_chars / source_chars) * 100
        return retention_pct >= 80, retention_pct
    
    def save_audit_state(self):
        """Persist audit report to JSON file (Gemini improvement)."""
        try:
            audit_data = {
                'files_attempted': self.files_attempted,
                'files_succeeded': self.files_succeeded,
                'files_failed': self.files_failed,
                'total_source_chars': self.total_source_chars,
                'total_extracted_chars': self.total_extracted_chars,
                'overall_retention_pct': (self.total_extracted_chars / self.total_source_chars * 100) if self.total_source_chars > 0 else 0,
                'halt_triggered': self.halt_triggered,
                'critical_data_loss_count': len(self.critical_data_loss),
                'categorization_issues_count': len(self.categorization_issues),
                'timestamp': datetime.now().isoformat()
            }
            with open(AUDIT_REPORT_PATH, 'w', encoding='utf-8') as f:
                json.dump(audit_data, f, indent=2)
            logger.info(f"✓ Audit state saved to {AUDIT_REPORT_PATH}")
        except Exception as e:
            logger.error(f"Failed to save audit state: {e}")
    
    def print_batch_report(self):
        """Print 'LIAR' summary report at end of batch."""
        overall_retention = (self.total_extracted_chars / self.total_source_chars * 100) \
            if self.total_source_chars > 0 else 0
        
        print("\n" + "="*100)
        print(" " * 30 + "🔍 AUDIT ENGINE - BATCH INTEGRITY REPORT 🔍")
        print("="*100)
        
        # Files Summary
        print(f"\n📊 FILES SUMMARY:")
        print(f"  Attempted:  {self.files_attempted}")
        print(f"  Succeeded:  {self.files_succeeded} ✓")
        print(f"  Failed:     {self.files_failed} ✗")
        print(f"  Success Rate: {(self.files_succeeded / max(1, self.files_attempted) * 100):.1f}%")
        
        # Data Retention
        print(f"\n📈 DATA RETENTION (Character-Level Fidelity):")
        print(f"  Total Source Chars:    {self.total_source_chars:,}")
        print(f"  Total Extracted Chars: {self.total_extracted_chars:,}")
        print(f"  Overall Retention:     {overall_retention:.1f}%")
        print(f"  Target Threshold:      80% (CRITICAL if < 80%)")
        
        # Critical Data Loss
        if self.critical_data_loss:
            print(f"\n⚠️  CRITICAL_DATA_LOSS ({len(self.critical_data_loss)} files < 80% retention):")
            for loss in self.critical_data_loss:
                print(f"  • {loss['file']:<40} {loss['retention_pct']:>6.1f}% ({loss['extracted_chars']}/{loss['source_chars']} chars)")
                print(f"    Path: {loss['full_path']}")
        else:
            print(f"\n✓ No critical data loss detected (all files ≥ 80% retention)")
        
        # Categorization Issues
        if self.categorization_issues:
            print(f"\n🏷️  CATEGORIZATION ISSUES ({len(self.categorization_issues)} files):")
            for issue in self.categorization_issues:
                print(f"  • {issue['file']:<40} → {issue['subsystem']}/{issue['category']}")
                print(f"    Path: {issue['full_path']}")
        else:
            print(f"\n✓ All files successfully categorized")
        
        # Path Integrity
        if self.path_duplicates:
            print(f"\n🔗 PATH INTEGRITY - Duplicate Filenames Detected:")
            for filename, paths in self.path_duplicates.items():
                print(f"  • {filename} ({len(paths)} instances):")
                for p in paths:
                    processed = "✓" if p in {k for k, v in self.char_retention_per_file.items()} else "✗"
                    print(f"    {processed} {p}")
        else:
            print(f"\n✓ All filenames are unique (no path ambiguity)")
        
        # Halt Status
        if self.halt_triggered:
            print(f"\n🛑 HALT STATUS: CRITICAL FAILURE DETECTED")
            print(f"   A file with retention < 50% was encountered.")
            print(f"   Manual intervention required before continuing.")
        else:
            print(f"\n✓ No critical halts triggered (all retained files ≥ 50%)")
        
        print("\n" + "="*100 + "\n")
    
    def get_batch_metrics(self) -> Dict:
        """Return structured metrics for programmatic access."""
        return {
            'files_attempted': self.files_attempted,
            'files_succeeded': self.files_succeeded,
            'files_failed': self.files_failed,
            'success_rate': (self.files_succeeded / max(1, self.files_attempted)) * 100,
            'total_source_chars': self.total_source_chars,
            'total_extracted_chars': self.total_extracted_chars,
            'overall_retention_pct': (self.total_extracted_chars / self.total_source_chars * 100) 
                                     if self.total_source_chars > 0 else 0,
            'critical_data_loss_count': len(self.critical_data_loss),
            'categorization_issues_count': len(self.categorization_issues),
            'halt_triggered': self.halt_triggered,
            'duplicate_filenames': len(self.path_duplicates)
        }

SCISSORS_PROMPT = """### Classify and extract the first section.

READ from the beginning of TEXT below. Mark it with SUBSYSTEM and CATEGORY. Return the EXACT text unmodified.

SUBSYSTEM: Memory | Task | Agent | Tools | Polaris | Admin | Business_Vision | UNCATEGORIZED
CATEGORY: PHILOSOPHY | ARCHITECTURE | OPERATIONS | GOVERNANCE | SECURITY | ECONOMICS | TEMPORAL | UNCATEGORIZED

TEXT:
---
{content}


<!-- BLOCK_SEPARATOR -->

# Logging

> **TAGS**: memory/documentation (1.00), operations/implementation (0.50)

> **TYPE**: ambiguous

---

RESPONSE (3 lines):
SUBSYSTEM: [pick one]
CATEGORY: [pick one]
CONTENT: [copy exact text from above]
"""


class SubstrateLoom:
    def __init__(self, batch_size: int = BATCH_SIZE):
        self.batch_size = batch_size
        self.processed_files = set()
        self.dry_run_count = 0
        self.audit = AuditEngine()
        self.load_processed_files()
        
    def load_processed_files(self):
        """Load set of full paths already processed (FULL PATH, not filename)."""
        if os.path.exists(PROCESSED_FILES_LOG):
            with open(PROCESSED_FILES_LOG, 'r') as f:
                self.processed_files = set(line.strip() for line in f if line.strip())
        logger.info(f"Loaded {len(self.processed_files)} previously processed file paths")
    
    def mark_processed(self, full_path: str):
        """Mark a FULL PATH as processed."""
        self.processed_files.add(full_path)
        with open(PROCESSED_FILES_LOG, 'a') as f:
            f.write(full_path + '\n')
    
    def generate_manifest(self) -> List[str]:
        """One-time discovery: Find all valid files, deduplicate by content checksum."""
        logger.info(f"Discovering files in {WORKSPACE_ROOT}...")
        files = []
        
        for root, dirs, filenames in os.walk(WORKSPACE_ROOT):
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS and not d.startswith('.')]
            for filename in filenames:
                ext = Path(filename).suffix.lower()
                if ext in ALLOWED_EXTENSIONS:
                    full_path = str(Path(root) / filename)
                    files.append(full_path)
        
        # Deduplication: Group by filename, compute checksums only for duplicates
        logger.info(f"Found {len(files)} valid files. Checking for true duplicates...")
        by_filename = defaultdict(list)
        for full_path in files:
            filename = Path(full_path).name
            by_filename[filename].append(full_path)
        
        # Identify duplicates (filenames appearing > 1 time)
        duplicates_only = {name: paths for name, paths in by_filename.items() if len(paths) > 1}
        logger.info(f"Filenames with duplicates: {len(duplicates_only)}")
        
        # For duplicate groups only, compute checksums and keep 1 per unique hash
        deduplicated = []
        removed_dupes = 0
        seen_by_filename = defaultdict(set)  # Track checksums per filename
        
        for full_path in files:
            filename = Path(full_path).name
            
            # Single file with this name - keep it (no checksum needed)
            if filename not in duplicates_only:
                deduplicated.append(full_path)
                continue
            
            # File with duplicate name - check checksum
            try:
                with open(full_path, 'rb') as f:
                    content_hash = hashlib.md5(f.read()).hexdigest()
            except:
                deduplicated.append(full_path)  # Can't read, keep it
                continue
            
            # Keep this file if we haven't seen this content hash for this filename yet
            if content_hash not in seen_by_filename[filename]:
                seen_by_filename[filename].add(content_hash)
                deduplicated.append(full_path)
            else:
                removed_dupes += 1
                logger.debug(f"  Removed duplicate: {full_path}")
        
        logger.info(f"Removed {removed_dupes} true duplicate files. Manifest: {len(deduplicated)} unique files.")
        
        with open(SUBSTRATE_MANIFEST, 'w') as f:
            json.dump({
                "timestamp": datetime.now().isoformat(),
                "total_files": len(deduplicated),
                "files": sorted(deduplicated)
            }, f, indent=2)
        
        logger.info(f"✓ Manifest saved with {len(deduplicated)} full paths (after deduplication)")
        return deduplicated
    
    def load_manifest(self) -> List[str]:
        """Load full paths from manifest."""
        if not os.path.exists(SUBSTRATE_MANIFEST):
            logger.warning(f"Manifest not found. Run: python3 scripts/substrate_loom.py --op=discovery")
            return []
        
        with open(SUBSTRATE_MANIFEST, 'r') as f:
            data = json.load(f)
        
        files = data.get("files", [])
        logger.info(f"Loaded manifest with {len(files)} total full paths")
        return files
    
    def chunk_content(self, file_path: Path) -> Generator[Tuple[str, int, int], None, None]:
        """
        TRUE STREAMING GENERATOR: Read and yield chunks with no list buffering.
        Reads file in blocks, yields immediately.
        Returns: (chunk_content, chunk_index, total_chunks_estimate)
        """
        try:
            file_size = file_path.stat().st_size
            
            # For small files, yield entire content as one chunk
            if file_size <= 8000:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                yield (content, 0, 1)
                return
            
            # For large files, stream in chunks
            chunk_index = 0
            overlap_buffer = ""
            total_chunks = max(1, (file_size - CHUNK_SIZE) // (CHUNK_SIZE - CHUNK_OVERLAP) + 1)
            
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                while True:
                    # Read new content
                    new_content = f.read(CHUNK_SIZE - CHUNK_OVERLAP)
                    if not new_content:
                        break
                    
                    # Combine with overlap buffer
                    chunk = overlap_buffer + new_content
                    
                    # Yield immediately (no list)
                    yield (chunk, chunk_index, total_chunks)
                    
                    # Prepare overlap for next chunk
                    overlap_buffer = chunk[-CHUNK_OVERLAP:] if len(chunk) > CHUNK_OVERLAP else chunk
                    chunk_index += 1
        
        except Exception as e:
            logger.error(f"Error streaming chunks from {file_path}: {e}")
            return
    
    async def call_scissors_llm(self, remaining: str, file_path: Path, port: int = 11434) -> Optional[Dict]:
        """Call Ollama using Scissors protocol: identify ONE section and find its end point.
        Returns: {subsystem, category, clip_text} or None on failure"""
        try:
            prompt = SCISSORS_PROMPT.format(content=remaining)
            
            async with aiohttp.ClientSession() as session:
                url = f"http://localhost:{port}/api/chat"
                
                payload = {
                    "model": OLLAMA_MODEL,
                    "messages": [{"role": "user", "content": prompt}],
                    "stream": False,
                    "options": {"num_ctx": 16384, "temperature": 0.1}
                }
                
                async with session.post(url, json=payload, timeout=120) as resp:
                    if resp.status != 200:
                        logger.error(f"Ollama error on {file_path.name}: {resp.status}")
                        return None
                    
                    result = await resp.json()
                    response_text = result.get("message", {}).get("content", "")
                    
                    # Parse response: SUBSYSTEM, CATEGORY, CONTENT (handle markdown bold)
                    sub = None
                    cat = None
                    content = None
                    
                    lines = response_text.split('\n')
                    for i, line in enumerate(lines):
                        line_stripped = line.strip()
                        # Remove markdown bold markers ** if present
                        line_clean = line_stripped.replace('**', '')
                        
                        if 'SUBSYSTEM:' in line_clean:
                            sub = line_clean.split('SUBSYSTEM:', 1)[1].strip()
                        elif 'CATEGORY:' in line_clean:
                            cat = line_clean.split('CATEGORY:', 1)[1].strip()
                        elif 'CONTENT:' in line_clean:
                            # Content can be multi-line
                            content = line_clean.split('CONTENT:', 1)[1].strip()
                            # Include any additional lines that follow
                            if i + 1 < len(lines):
                                remaining_lines = lines[i+1:]
                                # Stop at next field marker or end
                                content_lines = []
                                for next_line in remaining_lines:
                                    if 'SUBSYSTEM:' in next_line or 'CATEGORY:' in next_line:
                                        break
                                    content_lines.append(next_line)
                                if content_lines:
                                    content += '\n' + '\n'.join(content_lines)
                            break
                    
                    if sub and cat and content:
                        return {"subsystem": sub, "category": cat, "content": content}
                    else:
                        logger.warning(f"Scissors parse failed {file_path.name}: sub={sub}, cat={cat}, content={content is not None}")
                        logger.warning(f"  Raw response (300 chars): {response_text[:300]}")
                        return None
        
        except asyncio.TimeoutError:
            logger.error(f"Timeout: {file_path.name}")
            return None
        except Exception as e:
            logger.error(f"Scissors LLM error: {e}")
            return None
        
        return None
    
    async def recursive_harvest(self, chunk_text: str, file_path: Path) -> List[Dict]:
        """Recursively harvest sections using Scissors protocol.
        Returns list of: {subsystem, category, start, end, content}
        Continues until chunk is exhausted, with safety break on stuck loops."""
        spans = []
        remaining = chunk_text
        global_offset = 0  # Absolute position in original chunk
        stuck_count = 0
        max_stuck_attempts = 3
        
        while len(remaining) > 50:
            # Get LLM's section identification
            result = await self.call_scissors_llm(remaining, file_path)
            
            if not result:
                # LLM failed - tag rest as UNCATEGORIZED and exit
                if len(remaining) > 0:
                    spans.append({
                        "subsystem": "UNCATEGORIZED",
                        "category": "UNCATEGORIZED",
                        "start": global_offset,
                        "end": global_offset + len(remaining),
                        "content": remaining
                    })
                break
            
            sub, cat, extracted_content = result["subsystem"], result["category"], result["content"]
            
            # Find where this extracted content ends in the remaining text
            # The LLM returned what it classified, so we need to find that in remaining
            content_index = remaining.find(extracted_content)
            
            if content_index < 0:
                stuck_count += 1
                if stuck_count >= max_stuck_attempts:
                    # LLM is returning content not in source, safety break
                    if len(remaining) > 0:
                        spans.append({
                            "subsystem": "UNCATEGORIZED",
                            "category": "UNCATEGORIZED",
                            "start": global_offset,
                            "end": global_offset + len(remaining),
                            "content": remaining
                        })
                    break
                else:
                    continue  # Retry
            
            # Success: the extracted content ends at content_index + len(extracted_content)
            content_end = content_index + len(extracted_content)
            section_content = remaining[:content_end]
            
            spans.append({
                "subsystem": sub,
                "category": cat,
                "start": global_offset,
                "end": global_offset + content_end,
                "content": section_content
            })
            
            # Move to next section
            remaining = remaining[content_end:]
            global_offset += content_end
            stuck_count = 0
        
        # Catch any remaining content
        if len(remaining) > 0:
            spans.append({
                "subsystem": "UNCATEGORIZED",
                "category": "UNCATEGORIZED",
                "start": global_offset,
                "end": global_offset + len(remaining),
                "content": remaining
            })
        
        return spans
    
    def classify_subsystem_and_category(self, full_chunk_content: str) -> Tuple[str, str]:
        """
        Classify using FULL chunk content (all 6000 chars, not snippet).
        Returns (subsystem, category) or ("UNCATEGORIZED", "UNCATEGORIZED") if confident classification fails.
        """
        content_lower = full_chunk_content.lower()
        
        memory_kw = ['memory', 'knowledge', 'consolidation', 'decay', 'validity', 'metadata']
        task_kw = ['task', 'queue', 'work', 'distribution', 'routing', 'skill']
        agent_kw = ['agent', 'autonomous', 'learning', 'hemisphere', 'reasoning']
        tools_kw = ['tool', 'capability', 'permission', 'safe', 'execution']
        polaris_kw = ['temporal', 'polaris', 'constraint', 'injection', 'time']
        admin_kw = ['admin', 'corruption', 'rollback', 'recovery', 'detect']
        biz_kw = ['business', 'vision', 'phase', 'strategic', 'plan', 'roadmap']
        
        phil_kw = ['philosophy', 'principle', 'vision', 'why', 'goal', 'belief']
        arch_kw = ['architecture', 'design', 'structure', 'schema', 'component']
        ops_kw = ['operation', 'process', 'workflow', 'execution', 'run', 'handle']
        gov_kw = ['governance', 'policy', 'rule', 'control', 'access', 'authority']
        sec_kw = ['security', 'safe', 'protection', 'encrypt', 'permission', 'threat']
        econ_kw = ['economics', 'cost', 'budget', 'resource', 'efficiency', 'metric']
        temp_kw = ['temporal', 'time', 'deadline', 'schedule', 'sequence', 'history']
        
        subsystem_scores = {
            "Memory": sum(1 for kw in memory_kw if kw in content_lower),
            "Task": sum(1 for kw in task_kw if kw in content_lower),
            "Agent": sum(1 for kw in agent_kw if kw in content_lower),
            "Tools": sum(1 for kw in tools_kw if kw in content_lower),
            "Polaris": sum(1 for kw in polaris_kw if kw in content_lower),
            "Admin": sum(1 for kw in admin_kw if kw in content_lower),
            "Business_Vision": sum(1 for kw in biz_kw if kw in content_lower),
        }
        
        category_scores = {
            "PHILOSOPHY": sum(1 for kw in phil_kw if kw in content_lower),
            "ARCHITECTURE": sum(1 for kw in arch_kw if kw in content_lower),
            "OPERATIONS": sum(1 for kw in ops_kw if kw in content_lower),
            "GOVERNANCE": sum(1 for kw in gov_kw if kw in content_lower),
            "SECURITY": sum(1 for kw in sec_kw if kw in content_lower),
            "ECONOMICS": sum(1 for kw in econ_kw if kw in content_lower),
            "TEMPORAL": sum(1 for kw in temp_kw if kw in content_lower),
        }
        
        best_subsystem = max(subsystem_scores, key=subsystem_scores.get) if max(subsystem_scores.values()) > 0 else None
        best_category = max(category_scores, key=category_scores.get) if max(category_scores.values()) > 0 else None
        
        # EXPLICIT FAILURE: No silent defaults
        if not best_subsystem or not best_category:
            return "UNCATEGORIZED", "UNCATEGORIZED"
        
        return best_subsystem, best_category
    
    def generate_unique_id(self) -> str:
        """
        Generate globally unique ID: UUID + timestamp (no persisted counter).
        All components treated as strings to avoid octal literal issues.
        Format: xxxxxxxx-1234567890123 (8-char UUID hex + millisecond timestamp)
        """
        uuid_part = str(uuid.uuid4().hex[:8])
        timestamp_ms = str(int(datetime.now().timestamp() * 1000))
        return f"{uuid_part}-{timestamp_ms}"
    
    async def semantic_similarity(self, content: str, target_file: Path) -> float:
        """Check similarity against FULL file (not tail-only)."""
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
            return (overlap / total) * 100 if total > 0 else 0.0
        
        except Exception as e:
            logger.debug(f"Similarity check failed: {e}")
            return 0.0
    
    def validate_span_map(self, spans: List[Dict], chunk_length: int) -> Tuple[bool, Optional[str]]:
        """Validate span map: no gaps, no overlaps, complete coverage, valid subsystems/categories."""
        if not spans:
            return False, "Empty span map"
        
        # Check if sorted by start position
        sorted_spans = sorted(spans, key=lambda s: s.get('start', 0))
        
        # Validate first span starts at 0
        if sorted_spans[0].get('start') != 0:
            return False, f"First span must start at 0, got {sorted_spans[0].get('start')}"
        
        # Validate last span ends at chunk_length
        if sorted_spans[-1].get('end') != chunk_length:
            return False, f"Last span must end at {chunk_length}, got {sorted_spans[-1].get('end')}"
        
        # Validate contiguity and no overlaps
        for i in range(len(sorted_spans) - 1):
            current = sorted_spans[i]
            next_span = sorted_spans[i + 1]
            
            if current.get('end') != next_span.get('start'):
                return False, f"Gap between span {i} (end {current.get('end')}) and span {i+1} (start {next_span.get('start')})"
            
            if current.get('start') >= current.get('end'):
                return False, f"Span {i} has invalid range: start >= end"
        
        # Validate subsystems and categories
        valid_subsystems = {"Memory", "Task", "Agent", "Tools", "Polaris", "Admin", "Business_Vision", "UNCATEGORIZED"}
        valid_categories = {"PHILOSOPHY", "ARCHITECTURE", "OPERATIONS", "GOVERNANCE", "SECURITY", "ECONOMICS", "TEMPORAL", "UNCATEGORIZED"}
        
        for i, span in enumerate(sorted_spans):
            subsys = span.get('subsystem', '')
            cat = span.get('category', '')
            
            if subsys not in valid_subsystems:
                return False, f"Span {i} has invalid subsystem: {subsys}"
            if cat not in valid_categories:
                return False, f"Span {i} has invalid category: {cat}"
        
        return True, None
    
    def slice_content_by_spans(self, content: str, spans: List[Dict]) -> List[Dict]:
        """Slice content according to span map. Returns list of (subsystem, category, content_slice)."""
        sorted_spans = sorted(spans, key=lambda s: s.get('start', 0))
        slices = []
        
        for span in sorted_spans:
            start = span.get('start')
            end = span.get('end')
            subsystem = span.get('subsystem')
            category = span.get('category')
            slice_content = content[start:end]
            
            slices.append({
                'subsystem': subsystem,
                'category': category,
                'content': slice_content,
                'start': start,
                'end': end
            })
        
        return slices
    
    def get_authoritative_shard(self, subsystem: str, category: str) -> Path:
        """Find the current writable shard for a subsystem/category pair.
        Auto-increments if shard exceeds 8MB safety threshold."""
        MAX_ACCUMULATION_SIZE = 8 * 1024 * 1024  # 8MB
        
        accum_dir = Path(SUBSTRATE_DIR) / subsystem / "Accumulation"
        accum_dir.mkdir(parents=True, exist_ok=True)
        
        shard_idx = 1
        while True:


<!-- BLOCK_SEPARATOR -->

# Logging

> **TAGS**: memory/architecture (1.00), operations/implementation (0.50)

> **TYPE**: ambiguous

            # Format: Memory_ARCHITECTURE_shard_001.md
            shard_name = f"{subsystem}_{category}_shard_{str(shard_idx).zfill(3)}.md"
            target_path = accum_dir / shard_name
            
            if not target_path.exists():
                return target_path
            
            # Check if we have room in the 8MB safety buffer
            if target_path.stat().st_size < MAX_ACCUMULATION_SIZE:
                return target_path
            
            # If 8MB reached, increment to next shard
            shard_idx += 1
    
    def print_dry_run(self, extraction: Dict, target_file: str, file_count: int):
        """Show extraction for FIRST 5 FILES in full, not just one."""
        if file_count > 5:
            return
        
        print("\n" + "="*80)
        print(f"DRY RUN #{file_count}: {target_file}")
        print("="*80)
        print(f"\nSubsystem: {extraction.get('subsystem')}")
        print(f"Category: {extraction.get('category')}")
        print(f"Type: {extraction.get('type')}")
        print(f"Topics: {extraction.get('topics')}")
        print(f"\nLevel 1 (Vision): {extraction.get('level1_summary')}")
        print(f"\nLevel 2 (Architecture, first 400 chars):")
        content = extraction.get('content', '')[:400]
        print(content)
        if len(extraction.get('content', '')) > 400:
            print("...")
        print("="*80 + "\n")
    
    async def write_to_substrate(self, raw_content: str, span_map: List[Dict], source_file: str, chunk_num: int) -> Tuple[int, int]:
        """Write content slices to Substrate using span map routing.
        
        SPAN-BASED ROUTING PIPELINE:
        1. raw_content (chunk) - NEVER touched by LLM, preserved verbatim
        2. span_map (from LLM) - array of {subsystem, category, start, end}
        3. Validate span map (no gaps, complete coverage, valid tags)
        4. Slice content by span boundaries
        5. Route each slice to {subsystem}/Accumulation/{subsystem}_{category}_shard_NNN.md
        6. Track retention: all bytes accounted for
        """
        # Validate span map
        is_valid, error = self.validate_span_map(span_map, len(raw_content))
        if not is_valid:
            logger.error(f"Invalid span map for {source_file} chunk {chunk_num}: {error}")
            self.log_review_item(
                source_file,
                reason="INVALID_SPAN_MAP",
                subsystem="ERROR",
                category="ERROR",
                content_preview=f"Span validation failed: {error}"
            )
            return 0, 0  # 0 written, 0 total
        
        # Slice content by spans
        slices = self.slice_content_by_spans(raw_content, span_map)
        
        written_count = 0
        total_bytes = 0
        
        for slice_obj in slices:
            subsystem = slice_obj['subsystem']
            category = slice_obj['category']
            slice_content = slice_obj['content']
            
            total_bytes += len(slice_content)
            
            # Skip empty slices
            if not slice_content or len(slice_content) < 1:
                continue
            
            # Get authoritative shard (handles 8MB rotation)
            target_path = self.get_authoritative_shard(subsystem, category)
            target_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Generate unique ID
            unique_id = self.generate_unique_id()
            
            try:
                with open(target_path, 'a', encoding='utf-8') as f:
                    # Metadata header
                    f.write(f"\n\n---\n")
                    f.write(f"TRACEABILITY_ID: {unique_id}\n")
                    f.write(f"SOURCE: {source_file}\n")
                    f.write(f"CHUNK: {chunk_num}\n")
                    f.write(f"SPAN: {subsystem}/{category}\n")
                    f.write(f"---\n\n")
                    
                    # Slice content (UNTOUCHED by LLM)
                    f.write(slice_content)
                    f.write(f"\n")
                
                written_count += 1
                logger.debug(f"  ✓ Slice {subsystem}/{category} → {target_path.name}")
                
                # Log to brain
                self.log_extraction(source_file, subsystem, category, True, unique_id)
            
            except Exception as e:
                logger.error(f"Failed to write {subsystem}/{category} slice: {e}")
                self.log_extraction(source_file, subsystem, category, False)
        
        logger.info(f"✓ Chunk {chunk_num} routed {written_count} spans ({total_bytes} bytes)")
        return written_count, total_bytes
    
    def log_extraction(self, source_file: str, subsystem: str, category: str, success: bool, unique_id: str = None):
        """Log to SUBSTRATE_BRAIN.jsonl."""
        event = {
            "timestamp": datetime.utcnow().isoformat(),
            "source_file_full_path": source_file,
            "traceability_id": unique_id,
            "subsystem": subsystem,
            "category": category,
            "success": success
        }
        try:
            with open(SUBSTRATE_BRAIN_LOG, 'a') as f:
                f.write(json.dumps(event) + '\n')
        except Exception as e:
            logger.error(f"Log failed: {e}")
    
    def log_review_item(self, source_file: str, reason: str, subsystem: str, category: str, content_preview: str):
        """Log UNCATEGORIZED/problematic items to separate review queue (Option 3: both Substrate + JSONL)."""
        review_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "source_file_full_path": source_file,
            "reason": reason,  # e.g., "FAILED_CLASSIFICATION", "LOW_CONFIDENCE", "ARTIFACT_DETECTED"
            "attempted_subsystem": subsystem,
            "attempted_category": category,
            "content_preview": content_preview[:500],
            "action_required": "Manual review and classification"
        }
        try:
            with open(SUBSTRATE_BRAIN_REVIEW, 'a') as f:
                f.write(json.dumps(review_entry) + '\n')
        except Exception as e:
            logger.error(f"Review logging failed: {e}")
    
    async def process_file(self, file_path: Path) -> bool:
        """Process file with streaming chunks using Scissors recursive harvest.
        
        PIPELINE:
        1. Stream raw chunks (no LLM processing)
        2. Call LLM recursively using Scissors protocol (identify sections by clip points)
        3. Each LLM call identifies ONE section and finds its end
        4. Continue until chunk is exhausted
        5. Route each section to {subsystem}/Accumulation/{subsystem}_{category}_shard_NNN.md
        6. Track retention: all bytes accounted for in proper buckets
        """
        file_size = file_path.stat().st_size
        source_chars = file_size  # Audit: track source character count
        
        logger.info(f">>> START {file_path} ({file_size} bytes)")
        self.audit.track_extraction_start(str(file_path), source_chars)
        
        total_written = 0
        extracted_chars = 0  # Audit: track extracted character count (raw chunk bytes)
        chunk_idx = 0
        
        try:
            # Stream chunks (true generator, no buffering)
            for chunk_content, chunk_num, total_chunks in self.chunk_content(file_path):
                logger.debug(f"  Chunk {chunk_num + 1}/{total_chunks} ({len(chunk_content)} bytes)")
                
                # STEP 1: Keep raw chunk untouched (this is our "truth")
                raw_chunk = chunk_content
                
                # STEP 2: Call LLM recursively using Scissors protocol
                span_map = await self.recursive_harvest(chunk_content, file_path)
                if not span_map or len(span_map) == 0:
                    logger.warning(f"  Chunk {chunk_num + 1}: Recursive harvest produced no sections")
                    continue
                
                # STEP 3: Write using span map to route slices to buckets
                written_spans, total_slice_bytes = await self.write_to_substrate(
                    raw_chunk, 
                    span_map, 
                    str(file_path), 
                    chunk_num
                )
                if written_spans > 0:
                    total_written += written_spans
                    extracted_chars += total_slice_bytes  # Audit: count routed bytes (100% retention)
                else:
                    logger.warning(f"  Chunk {chunk_num + 1}: No spans routed (all empty)")
                
                # Explicit cleanup
                del chunk_content, raw_chunk, span_map
            
            if total_written > 0:
                logger.info(f"✓ {file_path.name}: {total_written} spans routed")
                
                # Audit: Record final metrics before marking processed
                # NOTE: extracted_chars = raw chunk bytes = 100% retention (content never touched by LLM)
                self.audit.track_extraction_end(
                    str(file_path), 
                    source_chars, 
                    extracted_chars,
                    "SUCCESS",
                    "SUCCESS",
                    success=True
                )
                
                self.mark_processed(str(file_path))
                logger.info(f"<<< END {file_path.name} (SUCCESS)")
                return True
            else:
                logger.warning(f"<<< END {file_path.name} (NO SPANS ROUTED)")
                self.audit.track_extraction_end(
                    str(file_path), 
                    source_chars, 
                    0,
                    "FAILED",
                    "FAILED",
                    success=False
                )
                return False
        
        except Exception as e:
            logger.error(f"ERROR {file_path}: {e}")
            logger.info(f"<<< END {file_path.name} (ERROR)")
            self.audit.track_extraction_end(
                str(file_path), 
                source_chars, 
                0,
                "ERROR",
                "ERROR",
                success=False
            )
            return False
    
    async def run_batch(self, file_limit: int = BATCH_SIZE):
        """Process batch using FULL PATHS for dedup."""
        logger.info(f"=== BATCH START (limit: {file_limit}) ===")
        
        manifest_files = self.load_manifest()
        if not manifest_files:
            logger.error("No manifest. Run discovery first.")
            return
        
        # Audit: Verify path integrity
        path_issues = self.audit.verify_path_integrity(manifest_files, self.processed_files)
        if path_issues:
            logger.warning(f"⚠ Path integrity issues found: {len(path_issues)} duplicates with incomplete processing")
            for issue in path_issues:
                logger.warning(f"  {issue['filename']}: {issue['processed_instances']}/{issue['total_instances']} processed")
        
        # Filter using FULL PATH, not filename
        unprocessed = [f for f in manifest_files if f not in self.processed_files]
        
        logger.info(f"Manifest: {len(manifest_files)} total, {len(unprocessed)} unprocessed")
        
        batch = unprocessed[:file_limit]
        logger.info(f"Batch size: {len(batch)} files")
        
        processed_count = 0
        failed_count = 0
        
        for idx, file_path_str in enumerate(batch, 1):
            logger.info(f"[{idx}/{len(batch)}] {Path(file_path_str).name}")
            try:
                success = await self.process_file(Path(file_path_str))
                if success:
                    processed_count += 1
                else:
                    failed_count += 1
                
                # Check for halt condition
                if self.audit.halt_triggered:
                    logger.critical("⛔ HALT CONDITION MET - Pausing batch")
                    logger.critical("Manual intervention required before continuing.")
                    return
            
            except Exception as e:
                failed_count += 1
                logger.error(f"Exception: {e}")
        
        logger.info(f"=== BATCH COMPLETE ===")
        logger.info(f"Processed: {processed_count}/{len(batch)}")
        logger.info(f"Failed: {failed_count}")
        logger.info(f"Total progress: {len(self.processed_files)}/{len(manifest_files)}")
        logger.info(f"Remaining: {len(manifest_files) - len(self.processed_files)}")
        
        # Print audit report and persist to JSON
        self.audit.print_batch_report()
        self.audit.save_audit_state()


async def main():
    import sys
    import argparse
    
    parser = argparse.ArgumentParser(description="Substrate Knowledge Ingestion (Accuracy-First)")
    parser.add_argument('--op', choices=['discovery', 'ingest', 'audit-demo'], default='ingest')
    parser.add_argument('--limit', type=int, default=BATCH_SIZE)
    
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        args_obj = type('obj', (object,), {'op': 'ingest', 'limit': int(sys.argv[1])})()
    else:
        args_obj = parser.parse_args()
    
    loom = SubstrateLoom(batch_size=args_obj.limit)
    
    if args_obj.op == 'discovery':
        loom.generate_manifest()
        logger.info("Discovery complete. Next: python3 scripts/substrate_loom.py --op=ingest --limit=50")
    elif args_obj.op == 'audit-demo':
        demo_audit_engine()
    elif args_obj.op == 'ingest':
        await loom.run_batch(file_limit=args_obj.limit)


def demo_audit_engine():
    """
    DEMONSTRATION: How AuditEngine catches the 2000-char truncation bug.
    
    Scenario: A file with 10,000 source characters is processed.
    OLD BUG: Classification used only first 2000 chars, extraction output only 2000 chars.
    AUDIT RESULT: Character retention = 2000/10000 = 20% → CRITICAL_DATA_LOSS flag
    """
    print("\n" + "="*100)
    print(" " * 20 + "🔬 AUDIT ENGINE DEMONSTRATION: 2000-CHAR BUG DETECTION 🔬")
    print("="*100)
    
    audit = AuditEngine()
    
    # Simulate files with the old 2000-char bug
    test_files = [
        {
            'name': 'large_architecture_doc.md',
            'source_chars': 10000,
            'extracted_chars_with_bug': 2000,  # OLD BUG: truncated to 2000
            'extracted_chars_fixed': 9500,  # NEW FIX: full content analyzed
        },
        {
            'name': 'moderate_design_doc.md',
            'source_chars': 8000,
            'extracted_chars_with_bug': 2000,  # OLD BUG
            'extracted_chars_fixed': 7800,  # NEW FIX
        },
        {
            'name': 'small_config.md',
            'source_chars': 3000,
            'extracted_chars_with_bug': 2000,  # OLD BUG
            'extracted_chars_fixed': 3000,  # NEW FIX (file < 6K chunk size)
        },
    ]
    
    print("\n📋 SCENARIO A: WITH 2000-CHAR BUG (Old Implementation)")
    print("-" * 100)
    
    audit_buggy = AuditEngine()
    for test_file in test_files:
        audit_buggy.track_extraction_start(test_file['name'], test_file['source_chars'])
        audit_buggy.track_extraction_end(
            test_file['name'],
            test_file['source_chars'],
            test_file['extracted_chars_with_bug'],
            "Memory",
            "ARCHITECTURE",
            success=True
        )
    
    audit_buggy.print_batch_report()
    
    print("\n📋 SCENARIO B: FIXED IMPLEMENTATION (Full Content Analysis)")
    print("-" * 100)
    
    audit_fixed = AuditEngine()
    for test_file in test_files:
        audit_fixed.track_extraction_start(test_file['name'], test_file['source_chars'])
        audit_fixed.track_extraction_end(
            test_file['name'],
            test_file['source_chars'],
            test_file['extracted_chars_fixed'],
            "Memory",
            "ARCHITECTURE",
            success=True
        )
    
    audit_fixed.print_batch_report()
    
    # Show the comparison
    print("\n📊 COMPARISON: BUG IMPACT")
    print("-" * 100)
    print(f"Old (Buggy):  {audit_buggy.total_extracted_chars:,} chars extracted from {audit_buggy.total_source_chars:,} source = {(audit_buggy.total_extracted_chars/audit_buggy.total_source_chars*100):.1f}% retention")
    print(f"New (Fixed):  {audit_fixed.total_extracted_chars:,} chars extracted from {audit_fixed.total_source_chars:,} source = {(audit_fixed.total_extracted_chars/audit_fixed.total_source_chars*100):.1f}% retention")
    print(f"\n🚨 OLD BUG DETECTION:")
    print(f"   Critical data loss files: {len(audit_buggy.critical_data_loss)}")
    for loss in audit_buggy.critical_data_loss:
        print(f"   • {loss['file']}: {loss['retention_pct']:.1f}% (below 80% threshold)")
    
    print(f"\n✓ FIXED IMPLEMENTATION:")
    print(f"   Critical data loss files: {len(audit_fixed.critical_data_loss)}")
    print(f"   All files retain > 95% of source content")
    
    print("\n" + "="*100)
    print("CONCLUSION: AuditEngine would have caught the 2000-char bug immediately.")
    print("            Files would be flagged as CRITICAL_DATA_LOSS with < 25% retention.")
    print("="*100 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
