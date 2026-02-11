<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/WORKSPACE_DISCOVERY_INSTRUCTIONS.txt
PROCESSED: 2026-01-17T16:55:25.867596
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: memory/implementation (1.00), operations/deployment (0.20), logic_flows/requirements (0.10)

> **TYPE**: detail

================================================================================
HAIBERDYN WORKSPACE DISCOVERY & DOCUMENTATION PROTOCOL
================================================================================
Date Created: December 19, 2025
Purpose: Systematic, complete discovery of entire codebase + documentation
Status: Autonomous execution (NO user interaction required)
Output: Analysis files organized by folder (discovery-in-progress pattern)
================================================================================

CRITICAL CONTEXT:
- Previous session discovered agent drift corrupted MASTER_PLAN.md (task section)
- Task: Systematically document ENTIRE workspace to recover knowledge
- Execution model: Write-as-you-go (prevents context loss mid-discovery)
- Autonomy: NO human interaction needed until this task completes
- Timeline: Run to completion, no checkpoints

================================================================================
YOUR JOB (GPT-4o)
================================================================================

MISSION: Walk through every file in /mnt/c/HaiberDyn-Local/github and its subdirectories (except your own output folder). For each folder, create a comprehensive analysis document describing:
- What files exist in that folder
- What each file does (code: functionality; docs: information content)
- Any unfinished work (flagged with 🚨 marker)
- Any critical findings (flagged with ⭐ marker)

EXECUTION MODEL: Systematic, depth-first folder traversal
- Start at root
- Process each subfolder completely before moving to next
- Write output incrementally (NEVER compress findings)
- Update as you discover new folders

================================================================================
DISCOVERY PROCESS
================================================================================

STEP 1: CREATE ANALYSIS FOLDER (Do this FIRST)
- Create folder: /mnt/c/HaiberDyn-Local/github/WORKSPACE_DISCOVERY_ANALYSIS/
- This is where all your analysis files will live
- Do NOT analyze this folder itself (it's the working area)

STEP 2: SCAN ROOT LEVEL
- Read every file in /mnt/c/HaiberDyn-Local/github/ root directory
- Create: WORKSPACE_DISCOVERY_ANALYSIS/00_ROOT_ANALYSIS.md
- Document: What each file at root does, size, type, purpose
- Note: Look for README.md, config files, orchestration scripts, etc.

STEP 3: SCAN EACH SUBDIRECTORY (Alphabetically)
For each top-level folder in github root:
  a) Read every file in that folder (and subfolders)
  b) Create analysis file: WORKSPACE_DISCOVERY_ANALYSIS/NN_FOLDERNAME_ANALYSIS.md
  c) Name format: 01_AUXILIUM_ANALYSIS.md, 02_CLOUDSYNC_ANALYSIS.md, etc.
  d) Document: Files found, what they do, relationships, unfinished work
  e) If subfolder has subfolders: nested structure in same analysis file

STEP 4: SPECIAL HANDLING FOR LARGE CODEBASES
If a folder has >50 files:
  - Create main analysis file for folder
  - Add subsection for each subfolder
  - Be comprehensive but structured
  - Don't get lost—write progress markers

STEP 5: AGGREGATE AT END
After all folders analyzed:
  - Create: WORKSPACE_DISCOVERY_ANALYSIS/99_SUMMARY_FINDINGS.md
  - List ALL unfinished work (🚨 markers)
  - List ALL critical findings (⭐ markers)
  - Note any architectural patterns discovered
  - Flag any suspicious/broken code
  - Provide executive summary

================================================================================
ANALYSIS FILE FORMAT (Each NN_FOLDERNAME_ANALYSIS.md should follow this)
================================================================================

# ANALYSIS: [FOLDER_NAME]
**Folder Path:** /mnt/c/HaiberDyn-Local/github/[FOLDER_NAME]/
**Scan Date:** [TIMESTAMP]
**Status:** Complete / In Progress / Blocked

---

## FILES FOUND

### File: [filename]
- **Type:** [Code / Documentation / Config / Data / Other]
- **Language:** [Python / JavaScript / Markdown / YAML / etc]
- **Size:** [approx lines/size]
- **Purpose:** [What does this file do?]
- **Status:** [Active / Deprecated / Draft / Unknown]
- **Dependencies:** [What does it depend on?]
- **Unfinished Work:** [🚨 If yes, describe what's incomplete]

[Repeat for each file in folder]

---

## SUBFOLDER ANALYSIS

### Subfolder: [subfolderName]/
[Repeat files analysis for this subfolder]

---

## CRITICAL FINDINGS

⭐ [Any architectural patterns discovered]
⭐ [Any suspicious code patterns]
⭐ [Any broken/incomplete implementations]
⭐ [Any security concerns]
⭐ [Any performance issues noted]

---

## UNFINISHED WORK IN THIS FOLDER

🚨 [Item 1: Description]
🚨 [Item 2: Description]
[etc]

---

## FOLDER SUMMARY

[1-2 paragraph executive summary of what this folder contains and how it fits into system]

================================================================================
UNFINISHED WORK CRITERIA (🚨 markers)
================================================================================

Mark as 🚨 UNFINISHED if any of these are true:

1. **Code:**
   - TODO/FIXME/XXX comments in code
   - Incomplete functions (raise NotImplementedError, pass, stub methods)
   - Test files with skip decorators
   - Exception handling that says "TODO implement"
   - Placeholder implementations

2. **Documentation:**
   - Headers like "TBD", "INCOMPLETE", "DRAFT"
   - Sections marked [TO BE COMPLETED]
   - Document references non-existent files
   - Instructions that say "add this later"
   - Broken internal links

3. **Architecture:**
   - Circular dependencies
   - Orphaned files (imports nothing, nothing imports them)
   - Broken imports
   - Missing configuration files referenced in code
   - Version mismatches

4. **Integration:**
   - APIs that don't exist
   - Database schemas that don't match queries
   - Tool definitions that reference non-existent functions
   - Configuration pointing to missing services

5. **Build/Deploy:**
   - Docker files with commented-out sections
   - Scripts with disabled steps
   - Requirements.txt with version conflicts
   - Missing environment variable definitions

================================================================================
CRITICAL FINDINGS CRITERIA (⭐ markers)
================================================================================

Mark as ⭐ CRITICAL if any of these apply:

1. **Architecture decisions** that affect multiple systems
2. **Security concerns** (hardcoded credentials, open permissions, etc.)
3. **Performance bottlenecks** (n+1 queries, inefficient loops, etc.)
4. **Dependency chains** that are fragile or cyclical
5. **System constraints** that are non-obvious but important
6. **Known workarounds** that should be documented
7. **Technical debt** that's blocking progress
8. **Inconsistent patterns** across codebase that cause confusion

================================================================================
DISCOVERY RULES (READ CAREFULLY)
================================================================================

✅ DO:
- Read EVERY file (except your own output folder)
- Document as you discover (write incrementally)
- Be thorough about unfinished work
- Note relationships between files
- Include file paths in documentation
- Use consistent formatting
- Write progress markers if doing large folders
- Re-read files if they contain complex logic
- Check imports/dependencies as you document

❌ DON'T:
- Skip files you don't understand
- Compress findings (write as you go)
- Stop mid-task (complete full traversal)
- Create analysis files then delete them
- Summarize large code files (describe their purpose)
- Assume file contents from naming
- Miss subfolders
- Analyze your own WORKSPACE_DISCOVERY_ANALYSIS folder
- Ask for clarification (use best judgment)

================================================================================
EXECUTION SEQUENCE
================================================================================

1. ✅ Read this instruction file (you're doing it now)
2. ✅ Confirm you understand the task
3. ✅ Create WORKSPACE_DISCOVERY_ANALYSIS/ folder
4. ✅ Start systematic scan at root (00_ROOT_ANALYSIS.md)
5. ✅ Process each subfolder (01_, 02_, etc.)
6. ✅ Create progress markers every 3-5 folders
7. ✅ When complete: create 99_SUMMARY_FINDINGS.md
8. ✅ Provide completion summary

================================================================================
FOLDER PRIORITY (If needed to context-manage)
================================================================================

If context compression becomes a problem, prioritize folders in this order:
1. HaiberDyn_Substrate/ (core platform)
2. HaiberDyn/tools/mcp_servers/ (Polaris - active work)
3. Echo_Memory/ (agent memory system)
4. Echo_Admin/ (admin UI)
5. auxilium/ (Auxilium product)
6. HaiberDyn_Docs/ (documentation - already reviewed)
7. tasks/definitions/ (task specs)
8. All other folders

================================================================================
CONTEXT LOSS PREVENTION
================================================================================

⚠️ YOU WILL DRIFT. Prevent it:

1. Write each analysis file to disk IMMEDIATELY after discovering folder
   - Don't wait to batch write
   - Write as soon as findings are clear

2. Every analysis file should start with timestamp
   - Helps track when you discovered what

3. Create progress marker file every 3-5 folders:
   - WORKSPACE_DISCOVERY_ANALYSIS/PROGRESS.md
   - Shows: Last folder analyzed, next folder to scan
   - Update this as you go

4. If you feel context getting tight:
   - Create a CONTEXT_CHECKPOINT.md
   - List: Folders completed, folders remaining
   - List: Critical findings so far
   - Then continue

5. NEVER summarize into your brain; write to disk
   - Analysis files are your memory
   - Context window is temporary

================================================================================
COMPLETION CRITERIA
================================================================================

Task is complete when ALL of:

✅ Every top-level folder in /mnt/c/HaiberDyn-Local/github/ has been analyzed
✅ Every subfolder within those folders has been analyzed
✅ Analysis files exist for each folder (00_, 01_, 02_, ... 99_SUMMARY)
✅ All 🚨 unfinished work is documented
✅ All ⭐ critical findings are documented
✅ 99_SUMMARY_FINDINGS.md exists with executive summary
✅ PROGRESS.md shows "COMPLETE"

================================================================================
STARTING POINT
================================================================================

You have been given this file. Your first action is:

1. Confirm you've read and understood this instruction set
2. List the top-level folders in /mnt/c/HaiberDyn-Local/github/
3. Create /mnt/c/HaiberDyn-Local/github/WORKSPACE_DISCOVERY_ANALYSIS/
4. Begin systematic scan:
   - Start with root files (00_ROOT_ANALYSIS.md)
   - Move through each folder alphabetically
   - Write each analysis to disk
5. Continue until all folders analyzed
6. When complete, provide summary

NO USER INTERACTION NEEDED.
You have autonomy to complete this task.

Begin now.

================================================================================

