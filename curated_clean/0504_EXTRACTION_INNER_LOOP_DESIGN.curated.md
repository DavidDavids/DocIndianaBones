<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/PROCESSING_INFRASTRUCTURE/EXTRACTION_INNER_LOOP_DESIGN.md
PROCESSED: 2026-01-17T16:55:27.606266
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: logic_flows/architecture (1.00), ai_compatibility/integration (0.30), rpg_optimizer/implementation (0.20)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# EXTRACTION INNER LOOP - COLLABORATIVE DESIGN

**Purpose**: Document the improved extraction algorithm design  
**Created**: 2025-12-24  
**Status**: In Design (being refined with user)  
**Design Approach**: Incremental reasoning with persistent tracking

---

## THE CORRECTED INNER LOOP ALGORITHM (COMPLETE)

```
EXTRACTION PROCESS LOOP
=======================

INITIALIZATION:
  - Load PROCESSING_MANIFEST.json
  - Load checkpoint: (file_id, line_number)
  - token_budget = 30k
  - Initialize subsystem output files if needed

MAIN LOOP:
  For current_file in files[file_id:]:
    
    INNER LOOP (Read Text Block):
      Open file at files[file_id]
      
      If line_number == 0:
        → Skip past --> (proprietary comment block)
        → Find first non-whitespace line
        → Set current_line = that line
      Else:
        → Jump to line_number in file
        → Set current_line = line_number
      
      While token_budget > 0 AND not EOF:
        
        Read next_line from file
        
        SEMANTIC ROUTING (no token cost):
          Analyze next_line
          Determine which subsystem(s) it belongs to
          Set: target_subsystems = [Memory|Task|Agent|Tools|Polaris|Admin|Business_Vision]
        
        Estimate tokens_needed for next_line
        
        If (current_tokens + tokens_needed) > token_budget:
          CHECKPOINT: save (file_id, current_line_number)
          RETURN: status="resumed"
        
        Append next_line to each target_subsystem file
        current_tokens += tokens_needed
        current_line_number += 1
      
      End While
      
      EOF CHECK:
        If EOF on this file:
          CHECKPOINT: save (file_id + 1, 0)  [next file, start of file]
          Continue to next iteration of MAIN LOOP
        Else:
          CHECKPOINT: save (file_id, current_line_number)  [this file, current position]
          RETURN: status="resumed"

UPDATE MANIFEST:
  - Save checkpoint
  - Record tokens consumed in this run
  - Record lines processed
  - Record subsystems updated
  - Record timestamp

RETURN:
  If all files processed: status="complete"
  If stopped for tokens: status="resumed"
```

### Key Design Decisions (Collaborated)

**Decision 1: Skip Comment Block Once Per File**
- User corrected: Skip to first non-whitespace line past -->
- Optimization: Only do this when line_number == 0
- Result: No duplicate logic for mid-file resumption

**Decision 2: Token-Managed Streaming**
- User specified: Start with 30k token budget
- Can extract partial file if tokens exhausted
- Can extract multiple files if they fit in budget
- Always respects budget ceiling

**Decision 3: Always Stop at EOF**
- User clarified: Stop at EOF, don't immediately load next file
- Checkpoint saves: Either (next_file_id, 0) or (current_file_id, line_N)
- Next invocation naturally either continues or starts fresh
- Prevents duplicate comment-block skipping

**Decision 4: Semantic Routing During Read**
- User noted: I dropped this from the algorithm
- Should be: As we read each line, determine subsystem relevance
- Route to appropriate subsystem files immediately
- Track which subsystems received which content

---

## STILL PENDING DESIGN

### What Determines Semantic Routing?
- Routing taxonomy not yet defined
- Need: Decision rules for mapping content → subsystems
- Question: One file to one subsystem or multiple?

### What Gets Extracted?
- Unclear: Full lines? Sections? Paragraphs?
- Need: Extraction unit definition

### Subsystem Semantics
- Need: Clear definition of what each subsystem manages:
  - Memory = ?
  - Task = ?
  - Agent = ?
  - Tools = ?
  - Polaris = ?
  - Admin = ?
  - Business_Vision = ?

---

## NEXT STEPS

1. Define semantic routing taxonomy
2. Define extraction units
3. Implement inner loop
4. Test on first file


