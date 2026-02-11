<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/CONSOLIDATION_CATEGORIZATION_LOGIC_EXTRACTION.md
PROCESSED: 2026-01-17T16:55:29.094793
NOTE: Original source file may no longer exist at this location.
-->

# CONSOLIDATION CATEGORIZATION LOGIC - PHASE 1 EXTRACTION

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.50), security/governance (0.30)

> **TYPE**: ambiguous

# CONSOLIDATION CATEGORIZATION LOGIC - PHASE 1 EXTRACTION

**Purpose**: Document the exact logic, code patterns, and rules for how the Phase 1 consolidation loop categorizes files into the 7 master categories and writes chunks to CONSOLIDATION_CATEGORIES_*.md files.

**Source Documents**:
- `/processing/to_ingest/0_REENTRY_PROTOCOL.md` - Master reentry protocol with 7 categories
- `/processing/BATCH_EXECUTOR.md` - Batch execution template with Phase 1 steps
- `/processing/COMPREHENSIVE_5_PHASE_ARCHITECTURE.md` - 5-phase architecture overview
- `/processing/BATCH_EXECUTOR.md` - Phase 1 batch structure details
- `/processing/CONTEXT_BUDGET_CONFIG.md` - Token allocation and batch sizing
- `/processing/to_ingest/CONSOLIDATION_CATEGORIES_1_PHILOSOPHY.md` - Working example

---

## 🎯 THE 7 MASTER CATEGORIES (MAPPING TABLE)

| # | Category | Purpose | File | Keywords |
|---|----------|---------|------|----------|
| 1 | **PHILOSOPHY** | Vision, principles, purpose, values, design, strategy, core beliefs | `CONSOLIDATION_CATEGORIES_1_PHILOSOPHY.md` | Vision, strategy, mission, values, trust, principles, moat, competitive advantage, business model |
| 2 | **PROCESS** | 7-Stage Development, gates, workflows, flows, procedures | `CONSOLIDATION_CATEGORIES_2_PROCESS.md` | Development stages, gates, workflows, procedures, processes, automation, handoff |
| 3 | **ECONOMICS** | Cost of Change, pricing, subscriptions, ROI, financial models | `CONSOLIDATION_CATEGORIES_3_ECONOMICS.md` | Cost, pricing, ROI, financials, burn rate, revenue, subscriptions, economics |
| 4 | **EVOLUTION** | Agent operating model, learning loops, collaboration, agent capabilities | `CONSOLIDATION_CATEGORIES_4_EVOLUTION.md` | Agents, learning, evolution, collaboration, operating model, AI capability, autonomy |
| 5 | **TEMPORAL_AWARENESS** | Knowledge cutoff, time-based reasoning, operational awareness, temporal context | `CONSOLIDATION_CATEGORIES_5_TEMPORAL_AWARENESS.md` | Knowledge cutoff, temporal, time-based, staleness, currency, recency |
| 6 | **SECURITY** | Threat model, compartmentalization, acceptable loss, confidentiality, security policies | `CONSOLIDATION_CATEGORIES_6_SECURITY.md` | Security, threat, compartmentalization, confidentiality, IP protection, access control |
| 7 | **DECISION_FRAMEWORK** | Decision processes, approval workflows, gates, decision criteria | `CONSOLIDATION_CATEGORIES_7_DECISION_FRAMEWORK.md` | Decision, approval, gate, criteria, workflow, framework, governance |

---

## 🔄 THE PHASE 1 MECHANICAL LOOP (From 0_REENTRY_PROTOCOL.md)

### Core Loop Structure
```
LOOP START:
  1. READ source file (typically 400-800 lines)
  2. SPLIT into logical chunks (ideally ~200 lines each for 5KB target)
  3. FOR EACH CHUNK:
     - Extract metadata (source path, line range, git info)
     - Analyze content (determine which of 7 categories it belongs to)
     - APPEND to appropriate CONSOLIDATION_CATEGORIES_[N].md
     - Log in CHUNK_PROCESSING_LOG.txt
  4. UPDATE FILE_PROCESSED count
  5. SAVE state (write to PHASE_1_REENTRY_STATE.md)
  6. RETURN (next session reads THIS FILE, knows exact position)
LOOP END
```

### Batch Structure (From BATCH_EXECUTOR.md)
```
BATCH DEFINITION:
- File Index: [N]/1435
- File Path: [FILEPATH]
- Chunk Range: [M] through [M+4] (5 chunks per batch)
- Total Chunks in File: [TOTAL]
- Category Assignment: [CATEGORY_NAME]
- Batch ID: BATCH_[N]_[M]-[M+4]

WORK STEPS (For each of 5 chunks):
  1. Read chunk [M] from source file
  2. Extract with metadata:
     - Source path, file index, chunk ID
     - Byte/line range, hash
     - Git author, commit, date
  3. Analyze & categorize (apply 7-category rules)
  4. Identify sub-category
  5. Append to CONSOLIDATION_CATEGORIES_[CATEGORY_NUM].md
  6. Log to CHUNK_PROCESSING_LOG.txt
  7. Repeat for chunks [M+1], [M+2], [M+3], [M+4]

COMPLETION ACTIONS:
  - Update PHASE_1_REENTRY_STATE.md with new position
  - Update CHUNK_PROCESSING_LOG.txt with batch status: COMPLETE
  - Check if batch reaches commit checkpoint (every 20 batches = 100 chunks)
  - If checkpoint: Stage files, git commit, update reentry commit hash
  - STOP (do not process chunk [M+5])
```

---

## 📝 KEY LOGIC: HOW TO READ A FILE

### Pseudocode Pattern
```python
# Read source file
with open(filepath, 'r') as f:
    content = f.read()

# Calculate total chunks needed
chunk_size = 5000  # bytes (approximately 5KB)
total_chunks = (len(content) + chunk_size - 1) // chunk_size

# Or by line count
line_buffer = []
for line in content.split('\n'):
    line_buffer.append(line)
    if len('\n'.join(line_buffer)) > 5000:  # 5KB threshold
        # Process this chunk
        chunk_text = '\n'.join(line_buffer)
        # [CATEGORIZE AND APPEND]
        line_buffer = []
```

### From Working Example (CONSOLIDATION_CATEGORIES_1_PHILOSOPHY.md)
```
## SOURCE: HaiberDyn_Docs_Reorganized/1_PHILOSOPHY/Strategic_Vision.md

**Source File**: HaiberDyn_Docs_Reorganized/1_PHILOSOPHY/Strategic_Vision.md  
**Lines**: 178  
**Ingested**: 2025-12-22T06:18:03.801060  
**Git Context**:
```
b3b6da6 Recovery: Reinitialize source of truth from local /mnt/c/HaiberDyn-Local/github
```
```

---

## 💡 KEY LOGIC: HOW TO SPLIT INTO 5KB CHUNKS

### Algorithm
```
CHUNK_SIZE = 5000 bytes (approximately 5KB)

FOR each line in file:
    ADD line to current_buffer
    
    IF length(current_buffer) >= CHUNK_SIZE:
        # This is a chunk boundary
        CHUNK = current_buffer
        
        # Extract metadata
        CHUNK_ID = hash(CHUNK)  # SHA256
        LINE_RANGE = [start_line, end_line]
        BYTE_RANGE = [start_byte, end_byte]
        GIT_INFO = {author, commit, date}
        
        # CATEGORIZE THIS CHUNK
        CATEGORY = determine_category(CHUNK)
        SUB_CATEGORY = identify_sub_category(CHUNK)
        
        # WRITE TO FILE
        append_to_file(
            filepath=f"CONSOLIDATION_CATEGORIES_{CATEGORY}_*.md",
            content=CHUNK,
            metadata={CHUNK_ID, LINE_RANGE, GIT_INFO}
        )
        
        # RESET BUFFER
        current_buffer = []
```

### Chunk Size Rationale (From CONTEXT_BUDGET_CONFIG.md)
- **5KB chunks** = approximately 1,000-1,500 tokens per chunk (Claude model tokenization)
- **Phase 1 batch**: 5 chunks × ~2,200 tokens overhead = **~13,000 tokens per batch**
- **Safe batch size**: ~5-10 batches per prompt (130,000-260,000 tokens leaves margin)

---

## 🎯 KEY LOGIC: HOW TO DETERMINE CATEGORY

### Categorization Rules (From 0_REENTRY_PROTOCOL.md and examples)

#### Category 1: PHILOSOPHY
**When to assign**: Chunk contains...
- Vision, mission, strategic direction
- Core principles, values, beliefs
- Competitive moat (invisible advantage)
- Business strategy, long-term goals
- Why HaiberDyn exists (purpose, values)
- Core competitive advantages
- Subconscious communication, trust principles

**Keywords**: vision, strategy, mission, values, trust, principles, moat, competitive advantage, business model, philosophy, purpose

**Example from working file**:
```
## CORE PRINCIPLE: TRUST THROUGH SUBCONSCIOUS COMMUNICATION

At the heart of HaiberDyn is a foundational realization: **Humans trust what they can 
subconsciously understand.**

This is PHILOSOPHY - explains WHY the business exists and what makes it unique.
```

#### Category 2: PROCESS
**When to assign**: Chunk contains...
- Development stages (phase 1-7)
- Gate definitions, gate criteria
- Workflows, procedures, processes
- How things get done (not vision, but execution)
- Automation procedures
- Handoff protocols
- Development flow, stage gates

**Keywords**: stage, gate, workflow, procedure, process, automation, handoff, flow, development, methodology

#### Category 3: ECONOMICS
**When to assign**: Chunk contains...
- Cost of Change framework
- Pricing models, subscriptions
- ROI calculations, financial projections
- Burn rate, revenue models
- Cost-benefit analysis
- Financial constraints

**Keywords**: cost, price, economics, ROI, revenue, burn, subscription, financial, money, budget

#### Category 4: EVOLUTION
**When to assign**: Chunk contains...
- Agent capabilities, learning models
- Autonomy framework, agent operating model
- Collaboration patterns between agents
- Agent hierarchy, role definitions
- Learning loops, improvement cycles
- Capability evolution over time

**Keywords**: agent, evolution, learning, collaboration, autonomy, capability, hierarchy, operating model

#### Category 5: TEMPORAL_AWARENESS
**When to assign**: Chunk contains...
- Knowledge cutoff information
- Time-based reasoning, temporal constraints
- Currency of information
- Operational awareness (when was this written?)
- Staleness detection
- Recency requirements

**Keywords**: temporal, knowledge cutoff, current, recent, dated, stale, temporal awareness, time-based

#### Category 6: SECURITY
**When to assign**: Chunk contains...
- Threat models, security threats
- Compartmentalization strategies
- Acceptable loss frameworks
- Confidentiality policies, IP protection
- Access control, authentication
- Security constraints

**Keywords**: security, threat, compartmentalization, confidentiality, IP, protection, access, control, secret

#### Category 7: DECISION_FRAMEWORK
**When to assign**: Chunk contains...
- Decision approval workflows
- Decision criteria, decision gates
- Approval processes, authorization
- Decision frameworks
- Governance structures
- Who decides what

**Keywords**: decision, approval, gate, criteria, workflow, governance, framework, authorize, approve

### Categorization Decision Process
```
FUNCTION determine_category(chunk_text):
    
    # 1. Extract keywords from chunk
    keywords = extract_keywords(chunk_text)
    
    # 2. Calculate similarity score to each category
    FOR each category in [1..7]:
        score = semantic_similarity(keywords, category_keywords[category])
    
    # 3. Check for primary indicators
    IF "vision" or "strategy" or "trust" in keywords:
        RETURN PHILOSOPHY
    ELSE IF "stage" or "gate" or "workflow" in keywords:
        RETURN PROCESS
    ELSE IF "cost" or "price" or "economics" in keywords:
        RETURN ECONOMICS
    ELSE IF "agent" or "evolution" or "learning" in keywords:
        RETURN EVOLUTION
    ELSE IF "temporal" or "knowledge cutoff" in keywords:
        RETURN TEMPORAL_AWARENESS
    ELSE IF "security" or "threat" or "confidential" in keywords:
        RETURN SECURITY
    ELSE IF "decision" or "approval" or "gate" in keywords:
        RETURN DECISION_FRAMEWORK
    
    # 4. Fall back to highest semantic similarity
    RETURN category_with_highest_score
    
    # 5. If tie or uncertain, mark for human review
    IF score < 0.65:
        MARK_FOR_REVIEW()
```

---

## 📤 KEY LOGIC: HOW TO APPEND TO CONSOLIDATION_CATEGORIES_N.MD

### File Format Pattern (From working example)

```markdown
# [N]_[CATEGORY_NAME] - [Category Description]
**Status**: Ingestion in progress
**Created**: [ISO timestamp]

## SOURCE: [ORIGINAL_FILE_PATH]

**Source File**: [ORIGINAL_FILE_PATH]  
**Lines**: [TOTAL_LINES]  
**Ingested**: [ISO timestamp]  
**Git Context**:
```
[git_commit_hash] [commit_message]
```

---

## [FIRST_SECTION_TITLE]
**Source:** [Where this came from] (Lines X-Y)  
**Purpose:** [What this section is about]  
**Last Updated:** [Date if known]

[ACCOUNTED FOR: Source = [FILENAME] (Lines X-Y)]

---

### Content of chunk goes here...

[Section content, preserving original formatting]

---

### Next source chunk...
```

### Pseudocode for Appending
```python
def append_chunk_to_category(category_num, chunk_text, metadata):
    """
    Append a chunk to the appropriate CONSOLIDATION_CATEGORIES file.
    
    Args:
        category_num: 1-7 (determined by categorize function)
        chunk_text: The actual content of the chunk
        metadata: {source_file, line_range, git_info, chunk_id, timestamp}
    """
    
    # 1. Determine target file
    category_names = {
        1: "PHILOSOPHY",
        2: "PROCESS", 
        3: "ECONOMICS",
        4: "EVOLUTION",
        5: "TEMPORAL_AWARENESS",
        6: "SECURITY",
        7: "DECISION_FRAMEWORK"
    }
    
    target_file = f"CONSOLIDATION_CATEGORIES_{category_num}_{category_names[category_num]}.md"
    filepath = f"/mnt/c/HaiberDyn-Local/github/{target_file}"
    
    # 2. Format chunk with metadata header
    formatted_chunk = f"""
## SOURCE: {metadata['source_file']}

**Source File**: {metadata['source_file']}  
**Lines**: {metadata['line_range']}  
**Ingested**: {metadata['timestamp']}  
**Git Context**:
```
{metadata['git_commit']} {metadata['git_message']}
```

---

[ACCOUNTED FOR: Source = {metadata['source_file']} (Lines {metadata['line_range']})]

---

{chunk_text}

---

"""
    
    # 3. Append to file
    with open(filepath, 'a') as f:
        f.write(formatted_chunk)
    
    # 4. Log in processing log
    log_chunk_processing(
        batch_id=metadata['batch_id'],
        chunk_id=metadata['chunk_id'],
        source_file=metadata['source_file'],
        category=category_num,
        status="COMPLETE",
        timestamp=metadata['timestamp']
    )
```

---

## 📊 BATCH CHECKPOINTS & GIT COMMITS (From CONTEXT_BUDGET_CONFIG.md)

### Phase 1 Commit Strategy
```
PHASE 1: Commit every 20 batches (20 × 5 = 100 chunks)

Example:
- Batches 1-20: Process 100 chunks → git commit "Phase 1: Ingested chunks 1-100"
- Batches 21-40: Process 100 chunks → git commit "Phase 1: Ingested chunks 101-200"
- ... continue until all 287 batches complete
```

### Token Monitoring During Execution
```
After completing each chunk in a batch, verify:
- Tokens used so far: [ACTUAL_TOKENS_USED]
- Tokens remaining: [REMAINING]
- Chunks completed this batch: [N]/[TOTAL]
- On track to complete batch: [YES|NO]

If tokens remaining drop below [AVAILABLE/REMAINING], STOP and report to user.
```

---

## 📋 STATE PERSISTENCE (PHASE_1_REENTRY_STATE.md)

The reentry state file tracks:
```
PHASE: 1/5 (INGEST & CATEGORIZE)
FILE: [INDEX]/1435 ([FILEPATH])
CHUNK: [M]/[TOTAL]
CATEGORY: [K]/7 ([NAME])
BATCH: [BATCH_NUM] (chunks [START:END])
STATUS: [READING|EXTRACTING|CATEGORIZING|APPENDING|LOGGING]

COMPLETED:
- Files processed: [N]
- Chunks processed: [M]
- Categories used: [1-7 with counts]
- Commits made: [N]

NEXT_ACTION: Process chunks [M+1] through [M+5] from file [N]
```

---

## 🗂️ CONSOLIDATION_CATEGORIES FILES OUTPUT

**Phase 1 creates 7 files** in root workspace:

```
/mnt/c/HaiberDyn-Local/github/
├── CONSOLIDATION_CATEGORIES_1_PHILOSOPHY.md
├── CONSOLIDATION_CATEGORIES_2_PROCESS.md
├── CONSOLIDATION_CATEGORIES_3_ECONOMICS.md
├── CONSOLIDATION_CATEGORIES_4_EVOLUTION.md
├── CONSOLIDATION_CATEGORIES_5_TEMPORAL_AWARENESS.md
├── CONSOLIDATION_CATEGORIES_6_SECURITY.md
└── CONSOLIDATION_CATEGORIES_7_DECISION_FRAMEWORK.md


<!-- BLOCK_SEPARATOR -->

# 🗂️ CONSOLIDATION_CATEGORIES FILES OUTPUT

> **TAGS**: memory/documentation (1.00), operations/implementation (0.40), technical_architecture/integration (0.20)

> **TYPE**: ambiguous

```

Each file:
- Grows as chunks are appended
- Preserves source metadata (file, lines, git info)
- Maintains original formatting of chunks
- Marked with "ACCOUNTED FOR" to prevent re-processing
- Timestamped for audit trail

---

## 📈 EXAMPLE: HOW A CHUNK FLOWS

### Input: MASTER_PLAN.md (Lines 1-50)
```markdown
# MASTER_PLAN

HaiberDyn is building an AI-first business empire grounded in trust...

This is strategic vision about why the company exists.
```

### Process
1. **Read**: Extract lines 1-50 from MASTER_PLAN.md (≈ 2.3KB)
2. **Extract metadata**:
   - Source: MASTER_PLAN.md
   - Lines: 1-50
   - Git: b3b6da6 Recovery: Reinitialize source of truth
   - Hash: SHA256 of content
   - Timestamp: 2025-12-22T06:18:03

3. **Analyze & Categorize**:
   - Keywords: "vision", "strategy", "trust", "business empire", "principles"
   - Decision: **CATEGORY 1 (PHILOSOPHY)** ✅

4. **Append to File**:
   ```
   CONSOLIDATION_CATEGORIES_1_PHILOSOPHY.md
   
   ## SOURCE: MASTER_PLAN.md
   **Source File**: MASTER_PLAN.md
   **Lines**: 1-50
   **Ingested**: 2025-12-22T06:18:03.801060
   **Git Context**: b3b6da6 Recovery...
   
   [ACCOUNTED FOR: Source = MASTER_PLAN.md (Lines 1-50)]
   
   # MASTER_PLAN
   
   HaiberDyn is building an AI-first business empire...
   ```

5. **Log**:
   - CHUNK_PROCESSING_LOG.txt: "BATCH_1_1-5: Chunk 1 (MASTER_PLAN.md:1-50) → CATEGORY 1 ✅"

---

## 🔑 KEY TAKEAWAYS: THE WORKING LOOP

1. **Read in chunks** (~5KB or ~200 lines per chunk)
2. **Extract metadata** (source file, line range, git info)
3. **Categorize** using 7-category rules (keyword matching + semantic similarity)
4. **Append** to `CONSOLIDATION_CATEGORIES_[N]_[NAME].md` with metadata header
5. **Log** entry in `CHUNK_PROCESSING_LOG.txt`
6. **Update** `PHASE_1_REENTRY_STATE.md` with new position
7. **Commit** git every 20 batches (100 chunks)

This loop repeats automatically, reading from the reentry state file, never losing position, never reprocessing chunks.

