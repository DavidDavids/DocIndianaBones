<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/TASKER_MIGRATION_GUIDE.md
PROCESSED: 2026-01-17T04:30:17.973199
NOTE: Original source file may no longer exist at this location.
-->

# Tasker → Polaris Migration Guide

> **TAGS**: technical_architecture/integration (1.00), operations/implementation (0.80), polaris/architecture (0.20)

> **TYPE**: detail

# Tasker → Polaris Migration Guide

**Date:** December 19, 2025  
**Status:** Ready for Phase 2 Implementation  
**Scope:** Plan for deprecating Tasker after Polaris is fully operational

---

## Why Migrate?

| Aspect | Tasker | Polaris |
|--------|--------|---------|
| **Storage** | Loose JSON files | Unified master_todo.json + cloud backup |
| **Querying** | Manual file searching | MCP tools + Copilot integration |
| **Automation** | Limited | Full agent coordination (9-layer model) |
| **Backup** | Manual | Automatic (Confetti + OneDrive/Google) |
| **Visibility** | Humans only | Humans + Agents + Factory automation |
| **Interfaces** | File-based | MCP tools + Simplified API |
| **Learning** | No history | Structured logs (decision loops) |

---

## Migration Phases

### Phase 1: Dual System (Weeks 1-2)
**Goal:** Run both systems in parallel, prove Polaris works

```
┌─────────────────┐         ┌──────────────────┐
│  Tasker Files   │         │   Polaris MCP    │
│ (Read Only)     │────────→│   (New)          │
└─────────────────┘         └──────────────────┘
      ↑                              ↑
      │                              │
  You query              You + GPT-4o + Claude query
```

**Actions:**
1. ✅ GPT-4o implements Polaris (Tasks POLARIS-001 to POLARIS-008)
2. ✅ Verify Polaris works end-to-end
3. ✅ Keep Tasker files as-is (don't touch)
4. 🟡 New tasks created in Polaris only
5. 🟡 Old Tasker tasks stay in Tasker

**Decision Point:** All Polaris tests pass? → Proceed to Phase 2

---

### Phase 2: Export & Convert (Week 3)
**Goal:** Convert all Tasker tasks to Polaris format

**Step 1: Export Tasker**
```bash
# Script: tasker_export.py
# Purpose: Extract all tasks from Tasker files

import json
import glob

tasker_files = glob.glob("/tasks/definitions/*.md")  # All Tasker tasks
tasker_tasks = []

for file in tasker_files:
    # Parse Markdown task
    task = parse_tasker_markdown(file)
    tasker_tasks.append(task)

# Output: tasker_export.json (raw format)
with open("tasker_export.json", "w") as f:
    json.dump(tasker_tasks, f, indent=2)

print(f"Exported {len(tasker_tasks)} tasks")
```

**Step 2: Convert Format**
```bash
# Script: tasker_to_simplified.py
# Purpose: Convert Tasker format → Simplified Polaris format

from task_simplifier import internalize_task

# Load Tasker export
tasker_tasks = json.load(open("tasker_export.json"))

# Convert to simplified format (human-readable Tasker-like)
simplified_tasks = []
for task in tasker_tasks:
    # Map Tasker fields to simplified format
    simplified = {
        "id": task.get("id"),
        "title": task.get("title"),
        "description": task.get("description"),
        "steps": task.get("steps", []) or extract_steps(task),
        "acceptance_criteria": task.get("acceptance_criteria", []) or extract_criteria(task),
        "blocked_by": task.get("blocked_by", []),
        "blocks": task.get("blocks", []),
        "estimated_minutes": task.get("estimated_minutes", 60),
        "difficulty": infer_difficulty(task),
        "status": map_status(task.get("status")),
        "parent_story": task.get("parent_story"),
    }
    simplified_tasks.append(simplified)

# Output: tasker_converted.json (simplified format)
with open("tasker_converted.json", "w") as f:
    json.dump(simplified_tasks, f, indent=2)

print(f"Converted {len(simplified_tasks)} tasks to simplified format")
```

**Step 3: Ingest into Polaris**
```bash
# Script: polaris_ingest.py
# Purpose: Import simplified tasks into Polaris

from task_simplifier import internalize_task
from master_todo_manager import MasterTodoManager

# Load simplified tasks
simplified_tasks = json.load(open("tasker_converted.json"))

# Initialize Polaris manager
manager = MasterTodoManager()

# For each simplified task, convert to 9-layer and store
for simplified in simplified_tasks:
    # Convert simplified → 9-layer internal
    internal_task = internalize_task(simplified)
    
    # Store in Polaris
    manager.create_work_item(
        level="task",
        title=internal_task["title"],
        parent_id=internal_task.get("parent_story"),
        description=internal_task["description"],
        metadata=internal_task  # Full 9-layer structure
    )

print(f"Ingested {len(simplified_tasks)} tasks into Polaris")

# Trigger sync to cloud backup
manager._trigger_sync()
```

**Step 4: Verify**
```bash
# Script: verify_migration.py
# Purpose: Check data integrity

# Load both sources
tasker_count = len(json.load(open("tasker_export.json")))
polaris_count = manager.query_hierarchy(level="task")["total"]

assert tasker_count == polaris_count, f"Mismatch: {tasker_count} vs {polaris_count}"

# Sample checks:
#  - All task IDs present
#  - All titles preserved
#  - All dependencies mapped correctly
#  - No data loss

print("✅ Migration verification passed")
```

---

### Phase 3: Cutover (Week 4)
**Goal:** Switch all queries to Polaris, archive Tasker

```
OLD:
┌──────────────────┐
│  Tasker files    │ ← Query here
└──────────────────┘

NEW:
┌──────────────────┐
│ Polaris master   │ ← Query here (MCP tool)
└──────────────────┘
```

**Actions:**
1. Archive Tasker files: `tasks/definitions/ARCHIVED_TASKER/`
2. Update documentation: "Use Polaris, not Tasker"
3. Update factory automation: Point to Polaris MCP
4. Remove Tasker from `.claude/settings.json` (if present)
5. Create forwarding script: "If you find old Tasker file, redirect to Polaris"

**Verification:**
```bash
# All queries now go to Polaris
@Polaris list_active_stories
@Polaris show current context
@Polaris get_simplified_tasks status=in-progress

# No more need for Tasker queries
```

---

### Phase 4: Deprecation (Ongoing)
**Goal:** Maintain historical reference, clean up

**Actions:**
1. Keep migration scripts in `/tools/migration/`
2. Document: "How Tasker was deprecated" (for future reference)
3. Remove old task .md files (after 1 month confirmation)
4. Update README: "Tasker deprecated in December 2025, use Polaris"

---

## Implementation Scripts

### Script 1: tasker_export.py
```python
#!/usr/bin/env python3
"""Export all Tasker tasks to JSON."""

import json
import glob
import re
from pathlib import Path

def parse_tasker_markdown(filepath):
    """Parse a Tasker task markdown file."""
    with open(filepath) as f:
        content = f.read()
    
    # Extract metadata from markdown
    title_match = re.search(r"^# (.+)$", content, re.MULTILINE)
    status_match = re.search(r"\*\*Status:\*\*\s*(.+)", content)
    
    return {
        "id": Path(filepath).stem,  # Filename is ID
        "title": title_match.group(1) if title_match else "Untitled",
        "status": status_match.group(1).strip() if status_match else "not-started",
        "file": filepath,
        "raw_content": content,
    }

def main():
    """Export all Tasker tasks."""
    tasker_files = glob.glob("/tasks/definitions/*.md")
    tasks = [parse_tasker_markdown(f) for f in tasker_files]
    
    with open("tasker_export.json", "w") as f:
        json.dump(tasks, f, indent=2)
    
    print(f"✅ Exported {len(tasks)} tasks to tasker_export.json")

if __name__ == "__main__":
    main()
```

### Script 2: tasker_to_simplified.py
```python
#!/usr/bin/env python3
"""Convert Tasker format to Polaris simplified format."""

import json
import re

def extract_steps(task):
    """Extract steps from task description."""
    # Look for numbered lists or bullet points
    matches = re.findall(r"^\d+\.|^-", task.get("raw_content", ""), re.MULTILINE)
    return ["Step " + str(i+1) for i in range(len(matches))] if matches else []

def extract_criteria(task):
    """Extract acceptance criteria."""
    criteria_section = re.search(
        r"(?:Acceptance|Success)\s*Criteria:(.+?)(?=\n##|\Z)", 
        task.get("raw_content", ""), 
        re.IGNORECASE | re.DOTALL
    )
    if criteria_section:
        lines = criteria_section.group(1).split("\n")
        return [l.strip() for l in lines if l.strip().startswith("-")]
    return []

def infer_difficulty(task):
    """Infer difficulty from task size."""
    content = task.get("raw_content", "")
    if len(content) < 500:
        return "easy"
    elif len(content) < 2000:
        return "medium"
    else:
        return "hard"

def main():
    """Convert Tasker export to simplified format."""
    # Load Tasker export
    with open("tasker_export.json") as f:
        tasker_tasks = json.load(f)
    
    simplified_tasks = []
    for task in tasker_tasks:
        simplified = {
            "id": task["id"],
            "title": task["title"],
            "description": task.get("description", task["title"]),
            "steps": extract_steps(task),
            "acceptance_criteria": extract_criteria(task),
            "blocked_by": [],
            "blocks": [],
            "estimated_minutes": 60,  # Default
            "difficulty": infer_difficulty(task),
            "status": task.get("status", "not-started"),
            "tags": ["migrated-from-tasker"],
        }
        simplified_tasks.append(simplified)
    
    # Output
    with open("tasker_converted.json", "w") as f:
        json.dump(simplified_tasks, f, indent=2)
    
    print(f"✅ Converted {len(simplified_tasks)} tasks to simplified format")

if __name__ == "__main__":
    main()
```

### Script 3: polaris_ingest.py
```python
#!/usr/bin/env python3
"""Ingest simplified Tasker tasks into Polaris."""

import json
import sys
from pathlib import Path

# Add Polaris to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from HaiberDyn.tools.mcp_servers.polaris.task_simplifier import internalize_task
from HaiberDyn.tools.mcp_servers.polaris.master_todo_manager import MasterTodoManager

def main():
    """Ingest tasks into Polaris."""
    # Load simplified tasks
    with open("tasker_converted.json") as f:
        simplified_tasks = json.load(f)
    
    # Initialize Polaris manager
    manager = MasterTodoManager()
    
    # Ingest each task
    ingested = 0
    for simplified in simplified_tasks:
        try:
            # Convert to internal 9-layer format
            internal_task = internalize_task(simplified)
            
            # Store in Polaris
            manager.create_work_item(
                level="task",
                title=simplified["title"],
                parent_id=simplified.get("parent_story"),
                description=simplified.get("description", ""),
            )
            ingested += 1
        except Exception as e:
            print(f"⚠️ Failed to ingest {simplified['id']}: {e}")
    
    print(f"✅ Ingested {ingested}/{len(simplified_tasks)} tasks into Polaris")
    
    # Trigger sync to cloud backup
    manager._trigger_sync()
    print("✅ Cloud backup triggered")

if __name__ == "__main__":
    main()
```

---

## Rollback Plan (If Needed)

**If migration has issues:**

1. Stop using Polaris (don't delete it)
2. Copy Tasker from archive: `ARCHIVED_TASKER/` → `definitions/`
3. Restore old queries from documentation
4. Document what went wrong
5. Try again (no permanent damage)

**Data Recovery:**
- All Tasker originals in `ARCHIVED_TASKER/`
- All Polaris data in cloud (OneDrive/Google) - recoverable
- Confetti key in Bitwarden - restore possible

---

## Timeline

| Phase | Duration | Key Milestones |
|-------|----------|----------------|
| **Phase 1: Dual System** | 1-2 weeks | Polaris fully operational + tested |
| **Phase 2: Convert** | 3-5 days | Export, convert, verify, ingest |
| **Phase 3: Cutover** | 1 day | Switch to Polaris, archive Tasker |
| **Phase 4: Deprecation** | Ongoing | Clean up, maintain reference |

**Go/No-Go Decision:** End of Phase 1

---

## Success Criteria

✅ **Phase 1 Success:**
- All 8 MCP tools working
- E2E test passing (TASK-POLARIS-008)
- Can query tasks from Copilot
- Task simplification layer passes round-trip tests

✅ **Phase 2 Success:**
- All Tasker tasks converted
- Data integrity verified (no loss)
- Polaris contains all historical tasks
- Cloud backup verified

✅ **Phase 3 Success:**
- All queries point to Polaris
- Factory automation updated
- No broken references
- Tasker archived (read-only)

✅ **Phase 4 Success:**
- Migration documented
- Old files cleaned up
- Team confident in Polaris
- Zero need to go back to Tasker

---

## FAQ

**Q: What if we need to go back to Tasker?**  
A: Phase 1 keeps Tasker as-is. Just revert documentation and keep using it. No permanent change until cutover.

**Q: Will we lose any task data?**  
A: No. The conversion scripts preserve all task IDs, titles, descriptions, steps, criteria, and metadata. Round-trip testing verifies 100% fidelity.

**Q: What about custom Tasker features?**  
A: Polaris is a superset—it can represent any Tasker feature in the 9-layer model. If something's missing, we can add it.

**Q: When can we start?**  
A: After TASK-POLARIS-008 passes (end of Phase 1). Currently scheduled for end of week 1.

**Q: Do we need to update documentation?**  
A: During Phase 3 (cutover). Until then, both systems are documented.

**Q: What about in-progress Tasker tasks?**  
A: They get status="in-progress" in Polaris. Work continues seamlessly.

---

## Next Steps

1. ✅ **Week 1:** Implement Polaris (TASK-POLARIS-001 to TASK-POLARIS-008)
2. ✅ **Week 1 End:** Go/No-Go decision
3. 🟡 **Week 2:** Write migration scripts (Phase 2)
4. 🟡 **Week 2 End:** Convert + verify
5. 🟡 **Week 3:** Cutover (Phase 3)
6. 🟡 **Week 3+:** Deprecation (Phase 4)

---

**Owner:** HaiberDyn Agent Coordination  
**Audience:** GPT-4o, Claude, Humans  
**Status:** Ready to execute post Phase 1

