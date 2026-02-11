<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/PROCESSING_INFRASTRUCTURE/PROCESSING_DISCOVERY_REENTRY_STATE.md
PROCESSED: 2026-01-17T04:30:18.023418
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: memory/documentation (1.00), state_management/implementation (0.70)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# LOOP GUARDRAIL - Persistent Anchor for Discovery Cycle

**Purpose**: Prevent Claude from losing place in processing loop by chasing false work boundaries  
**Authority**: PROCESSING_MANIFEST.json (source of truth for loop state)  
**Last Updated**: 2025-12-24

---

## THE GUARDRAIL (Read this every time)

**YOU ARE NOT STARTING FRESH. YOU ARE IN A LOOP.**

The current processing loop is:
```
PROCESSING_INFRASTRUCTURE/PROCESSING_MANIFEST.json
    ↓
    Shows current subsystem status (Memory, Task, Agent, Tools, Polaris, Admin, Business_Vision)
    Shows which files have been extracted
    Shows what's been routed to INBOXes
    ↓
YOUR JOB: Continue the loop where it left off
```

---

## WHAT IS YOUR SOURCE OF TRUTH?

**NOT**: PROJECT_STATUS.md (that's for overall phases)  
**NOT**: ACTIVE_PLAN.md (that's for session-level work)  
**NOT**: Files in root (they get polluted with your creations)  
**NOT**: Documents 1-3 categorization state (that's validation baseline, don't touch)

**YES**: `/HaiberDyn-Authority/PROCESSING_INFRASTRUCTURE/PROCESSING_MANIFEST.json`

---

## YOUR LOOP STATE IS HERE

```
/HaiberDyn-Authority/PROCESSING_INFRASTRUCTURE/PROCESSING_MANIFEST.json
├── metadata.purpose → Why we're doing this
├── discovery_schedule.order → Which subsystems in sequence (Memory → Task → Agent → Tools → Polaris → Admin → Vision)
├── subsystems[Memory|Task|Agent|Tools|Polaris|Admin|Business_Vision]
│   ├── status → not_started | in_progress | completed | inbox_processed
│   ├── files_processed → Count of files read
│   ├── content_items_extracted → Count of sections pulled
│   └── target_directories → Where to write extracted content
└── extractions[] → List of each extraction (source file, destination, date)
```

---

## WHAT IS THE 52-FILE LIST?

**Authority Source**: `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/ROOT_FILES_AUDIT.md`  
**Section**: GROUP 1-8 (lines ~50-340)  
**Files listed**: #1 through #52, manually verified, clean (no polluted files)

**The 52 Original Files**:
1. MASTER_CHECKPOINT_DEC23_2025.md
2. DESIGN_STATE_CHECKPOINT_DEC23_2025.md
3. ARCHITECTURE_RECOVERY_ANALYSIS_DEC23.md
4. COMPLETE_SOLUTION_SUMMARY.md
5. PHASE_1_3_EXECUTION_COMPLETE.md
6. PHASE_1_3_PROCESSING_COMPLETE.md
7. PHASES_1-7_COMPLETE_READY_FOR_REVIEW.md
8. HEMISPHERIC_SPECIALIZATION_ARCHITECTURE.md
9. CODEBASE_AUDIT_DEC23_2025.md
10. CLAUDE_AGENTS_LLM_CHALLENGES_ARCHITECTURE.md
11. CONTEXT_INJECTION_PROBLEM_SPACE.md
12. COMPRESSION_AND_DISPLAY_SOLUTIONS.md
13. PHASE_3_COMPONENTS.md
14. PHASE_3_ARCHITECTURE_REENTRY_STATE.md
15. PHASE_3_PROBLEM_SYNTHESIS.md
16. PHASE_3_INTEGRATION_ANALYSIS.md
17. PHASE_3_INTEGRATION_ANALYSIS.md
18. PHASE_3_EXISTING_ASSETS.md
19. PHASE_4_COMPLETE_FINAL.md
20. PHASE_4_CHECKPOINT_1.md
21. PHASE_4_CHECKPOINT_2.md
22. PHASE_4_DOCUMENTATION_INDEX.md
23. PHASE_4_IMPLEMENTATION_ROADMAP.md
24. PHASE_4_QUICK_START.md
25. PHASE_4_START_HERE.md
26. PHASE_4c_INTEGRATION_AUDIT.md
27. PHASE_2_INTEGRATION_ARCHITECTURE_PLAN.md
28. PHASE_2B_DEDUP_STATUS.md
29. REENTRANT_PROCESS_TEMPLATE_EXTRACTION_COMPLETE.md
30. REENTRANT_PROCESS_TEMPLATE_INDEX.md
31. CHUNK_REVIEW_PROCESS_STATEFUL.md
32. CHUNK_REVIEW_TEMPLATE.md
33. CHUNKED_ARCHITECTURE_FRAMEWORK.md
34. DOCUMENT_PLACEMENT_GOVERNANCE.md
35. RESEARCH_SYNTHESIS_LLM_ARCHITECTURE_2025.md
36. LLM_RESEARCH_LANDSCAPE_SYNTHESIS.md
37. TEMPORAL_REASONING_PROBLEM_SPACE.md
38. TRACE_COMPLETE_SYSTEM_FLOW.md
39. TRACING_FINDINGS.md
40. CONTEXT_GATHERING_COMPREHENSIVE_PLAN.md
41. LOOP_1_ARCHITECTURE_RECONNAISSANCE.md
42. KNOWLEDGE_FILES_INVENTORY.md
43. FILES_CREATED_BY_CLAUDE_CLASSIFICATION.md
44. COMPREHENSIVE_INVENTORY.md
45. FILE_DEDUP_OPTIMIZATION_REPORT.md
46. START_HERE_PROCESSING_COMPLETE.md
47. START_HERE_NEXT_SESSION.md
48. RETURN_HANDOFF_BRIEF.md
49. TODO_ITEMS.md
50. SESSION_SUMMARY_DEC22_EVENING.md
51. SESSION_SUMMARY_DEC23_PHASE_4_PLANNING.md
52. GEMINI_COPILOT_PUBLIC_STANCE.md

**Read location**: `/mnt/c/HaiberDyn-Local/github/[FILENAME]`  
**Do NOT use**: Current root directory listing (`ls` in `/mnt/c/HaiberDyn-Local/github/`) - it includes files YOU created  
**DO use**: This numbered list 1-52 only

---

## EXACT LOOP STRUCTURE

**Read from**:
```
/mnt/c/HaiberDyn-Local/github/[FILE_1_THROUGH_52_ONLY]
```

**Write extracted content to**:
```
/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/Substrate/[Subsystem]/Docs/[CATEGORY].md
```

Where:
- **[Subsystem]**: Memory | Task | Agent | Tools | Polaris | Admin (or `/Docs/` for Business_Vision)
- **[CATEGORY]**: PHILOSOPHY | ARCHITECTURE | OPERATIONS | SECURITY | TEMPORAL | ECONOMICS | GOVERNANCE

**Write loop tracking to**:
```
/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/PROCESSING_INFRASTRUCTURE/PROCESSING_MANIFEST.json
```

**NEVER write to**:
```
❌ /mnt/c/HaiberDyn-Local/github/ (root) - except reading the 52 files
❌ /mnt/c/HaiberDyn-Local/github/.github/
❌ Anywhere outside /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/
```

---

## THE LOOP (Per Subsystem) - TOKEN-BUDGET BASED BATCHING

**Critical**: Loop by TOKEN BUDGET (~30k per batch), NOT by file count. Files vary in size (200-1400 lines).

```
FOR each subsystem in [Memory, Task, Agent, Tools, Polaris, Admin, Business_Vision]:
  
  token_budget = 30000  # Start fresh per batch
  files_to_process = [52-FILE_LIST]  # All 52 files in order
  files_read_this_batch = []
  
  WHILE files_to_process not empty:
    
    # PHASE 1: READ FILES UNTIL TOKEN BUDGET HIT
    WHILE token_budget > 5000 AND files_to_process not empty:
      file = files_to_process.pop(0)
      file_content = Read(/mnt/c/HaiberDyn-Local/github/[file]) completely
      files_read_this_batch.append({file, file_content})
      token_budget -= estimate_tokens(file_content)  # Deduct from budget
    
    # PHASE 2: EXTRACT FROM ALL FILES READ THIS BATCH
    FOR each {file, file_content} in files_read_this_batch:
      memory_sections = extract_[Subsystem]_content(file_content)
      
      FOR each section in memory_sections:
        category = classify_section(section)  # PHILOSOPHY|ARCHITECTURE|OPERATIONS|SECURITY|TEMPORAL|ECONOMICS|GOVERNANCE
        append_to_kb(/HaiberDyn-Authority/Substrate/[Subsystem]/Docs/[category].md, section)
        write_extraction_tag(section, file, [Subsystem], category, destination)
    
    # PHASE 3: UPDATE MANIFEST
    update_manifest({
      subsystems.[Subsystem].files_processed += len(files_read_this_batch),
      subsystems.[Subsystem].content_items_extracted += count(sections),
      extractions[].append({file, destination, date, category, extraction_tag})
    })
    
    # PHASE 3.5: ARCHIVE SOURCE FILES (After complete extraction)
    FOR each {file} in files_completely_extracted_this_batch:
      move /mnt/c/HaiberDyn-Local/github/[file] → /mnt/c/HaiberDyn-Local/github/.archive/[file]
      mark_in_manifest({file, "archived": true, "archive_date": now, "subsystems_completed": [...]})
      subsystems.[Subsystem].files_archived += 1
    
    # PHASE 4: RESET FOR NEXT BATCH
    files_read_this_batch = []
    token_budget = 30000  # Fresh budget for next batch
    
    # PHASE 5: REFRESH CONSTRAINTS (READ WORK_CONTRACT AT BOTTOM OF BATCH)
    # This ensures constraints are freshest in memory when looping continues or context compresses
    Read: $WRITE_BASE_DIRECTORY/WORK_CONTRACT.md (full file)
    Review: WRITE_BASE_DIRECTORY, LOOP_DIRECTORY, token budget limits, batch boundary discipline
    
    # If more files remain, loop continues. Otherwise move to next subsystem.
  
  WHEN all 52 files done for this subsystem:
    - Set subsystems.[Subsystem].status = "completed"
    - MOVE TO NEXT SUBSYSTEM
  
WHEN all subsystems done:
  - INBOX processing
  - Final aggregation
  - Mark PROCESSING_MANIFEST complete
```

**Key points**:
- Each batch gets ~30k tokens
- Read files sequentially until approaching token limit
- Extract all read files before starting next batch
- Token budget resets per batch
- Stop batch when token_budget < 5000 (safety margin)

1. **Open PROCESSING_MANIFEST.json**
   - Which subsystem is "in_progress"? → That's where you are
   - Which subsystem is "not_started" next? → That's where you go

2. **Find the 52-file list** (in ROOT_FILES_AUDIT.md, lines XXX-XXX)
   - Use this list, not the current root directory
   - This list is clean (no polluted files)

3. **Continue reading files from where you left off**
   - Extract Memory-relevant content
   - Append to `/Substrate/Memory/Docs/[CATEGORY].md`
   - Strip old extraction tags
   - Add new extraction tags to source files
   - Update PROCESSING_MANIFEST.json with extraction records

4. **Only when all 52 files are done**
   - Mark subsystem as completed
   - Move to next subsystem
   - Update PROCESSING_MANIFEST.json status

---

## CRITICAL: WHY THIS MATTERS

The validation phase depends on:
- Processing the SAME 52 original files (not 66 including polluted files)
- Extracting to proper subsystem structures
- Comparing outputs to Documents 1-3 baseline

If you process a different file set, validation fails and all work is useless.

---

## THE LOOP STOPS YOU FROM:

❌ Creating SOURCE_FILES_INVENTORY.md without approval  
❌ Reading from root directory listing (use ROOT_FILES_AUDIT instead)  
❌ Assuming you know which phase/subsystem you're in (check MANIFEST first)  
❌ Creating new files outside HaiberDyn-Authority/ (read guardrail in WORK_CONTRACT first)  
❌ Jumping to next subsystem without updating MANIFEST  

---

## YOU ARE HERE (Check MANIFEST for current state)

**Subsystem in progress**: [Check PROCESSING_MANIFEST.json → subsystems → status field]  
**Files processed so far**: [Check PROCESSING_MANIFEST.json → subsystems → files_processed]  
**Next file to read**: [Find in ROOT_FILES_AUDIT numbered list, starting from where you left off]  

---

**Authority**: This guardrail is permanent. It will not change.  
**Review Frequency**: Every session, before any file operations.  
**Updates Allowed**: Only to record loop progress in PROCESSING_MANIFEST.json.  
**Modifications Forbidden**: Do not edit this file; it is fixed guidance.


