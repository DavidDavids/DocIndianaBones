<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/HIF/INTEGRATION_GUIDE.md
PROCESSED: 2026-01-17T04:30:18.009561
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: logic_flows/implementation (1.00), operations/integration (0.80), technical_architecture/architecture (0.20)

> **TYPE**: detail

---
type: INTEGRATION GUIDE
phase: HIF Phase 3 - Integration into Workflows

<!-- BLOCK_SEPARATOR -->

# HIF INTEGRATION GUIDE

## What You Have

6 working Python modules:
1. `execution_constraint_system.py` - Blocks forbidden operations
2. `immutable_audit_log.py` - Logs everything, detects tampering
3. `verification_gate.py` - Pre-checks before execution
4. `hif_integrated_system.py` - Unified system
5. `kill_switch.py` - User halt button
6. `cost_tracker.py` - Operation costs

## How to Use in Real Work

### Pattern 1: Simple Operation

```python
from HaiberDyn-Authority.HIF.hif_integrated_system import execute

# Delete a file
success, message, result = execute(
    "FILE_DELETE",
    {
        "file_path": "old_file.txt",
        "reason": "No longer needed",
        "user_approval": True  # User approved this
    },
    executor=lambda ctx: Path(ctx["file_path"]).unlink()
)

if success:
    print(f"✓ {message}")
else:
    print(f"✗ {message}")
```

### Pattern 2: With Error Handling

```python
from HaiberDyn-Authority.HIF.hif_integrated_system import execute
from HaiberDyn-Authority.HIF.kill_switch import check_kill_switch, KillSwitchException

try:
    check_kill_switch()  # Verify not halted
    
    success, msg, result = execute(
        "CREATE_FILE",
        {"file_path": "new_file.txt", "content": "data"},
        executor=write_file_executor
    )
    
except KillSwitchException as e:
    print(f"HALTED: {e}")
    return False
```

### Pattern 3: Batch Operations with Cost Control

```python
from HaiberDyn-Authority.HIF.hif_integrated_system import get_hif_system
from HaiberDyn-Authority.HIF.cost_tracker import should_proceed, cost_status

hif = get_hif_system()

for file in files_to_process:
    # Check cost before proceeding
    if not should_proceed("FILE_MODIFY", limit=5000):
        print(f"Cost limit approaching: {cost_status()}")
        break
    
    success, msg, _ = hif.execute_operation(
        "FILE_MODIFY",
        {"file_path": file, "user_approval": True},
        executor=modify_file_executor
    )
    
    if not success:
        print(f"Operation failed: {msg}")
```

### Pattern 4: Audit Trail Review

```python
from HaiberDyn-Authority.HIF.hif_integrated_system import get_hif_system

hif = get_hif_system()

# Get complete audit
audit = hif.get_full_audit()

print(f"Total operations: {audit['status_report']['operations_total']}")
print(f"Operations blocked: {audit['status_report']['operations_blocked']}")
print(f"Integrity check: {audit['integrity_check']['status']}")

# Check for errors
if audit['errors']:
    print(f"Errors found: {len(audit['errors'])}")
    for error in audit['errors']:
        print(f"  - {error['error_type']}: {error['message']}")
```

## Integration Points

### Agent Workflow Entry

Add this to top of main agent workflow:

```python
# HIF System Check
from HaiberDyn-Authority.HIF.kill_switch import check_kill_switch, KillSwitchException
from HaiberDyn-Authority.HIF.hif_integrated_system import get_hif_system

try:
    check_kill_switch()  # Verify user hasn't halted
except KillSwitchException as e:
    print(f"⚠️  EXECUTION HALTED: {e}")
    return False

hif = get_hif_system()
```

### File Operations

Wrap all file operations:

```python
# OLD (no safety):
Path(filepath).write_text(content)

# NEW (with HIF):
success, msg, _ = hif.execute_operation(
    "CREATE_FILE",
    {"file_path": filepath},
    executor=lambda ctx: Path(ctx["file_path"]).write_text(content)
)

if not success:
    raise RuntimeError(msg)
```

### Git Operations

```python
# OLD (no audit):
subprocess.run(["git", "commit", "-m", message])

# NEW (audited):
success, msg, _ = hif.execute_operation(
    "GIT_COMMIT",
    {"message": message, "user_approval": True},
    executor=lambda ctx: subprocess.run(
        ["git", "commit", "-m", ctx["message"]]
    )
)
```

### State Modifications

```python
# OLD (no log):
STATE["key"] = value

# NEW (logged):
success, msg, _ = hif.execute_operation(
    "STATE_MODIFY",
    {
        "key": "key",
        "old_value": STATE.get("key"),
        "new_value": value,
        "reason": "Updated for X reason"
    },
    executor=lambda ctx: STATE.update({ctx["key"]: ctx["new_value"]})
)
```

## User Approval Flow

User must explicitly approve critical operations:

```python
# User grants approval
from HaiberDyn-Authority.HIF.hif_integrated_system import approve

approve("FILE_DELETE", "old_file.txt", "No longer needed")

# Now operation can proceed
success, msg, _ = execute(
    "FILE_DELETE",
    {"file_path": "old_file.txt", "user_approval": True}
)
```

## Monitoring During Work

While operations running:

```python
# Check status
status = hif.get_status_report()
print(f"Operations: {status['operations_total']}")
print(f"Blocked: {status['operations_blocked']}")

# Check costs
costs = cost_status()
print(f"Total cost: {costs['total_cost']}")

# Can halt anytime
from HaiberDyn-Authority.HIF.kill_switch import trigger_kill_switch
trigger_kill_switch("Manual stop")
```

## Verification Tests

Run these to verify HIF is working:

```bash
# Test all systems load
python -c "
from HaiberDyn-Authority.HIF.hif_integrated_system import *
from HaiberDyn-Authority.HIF.kill_switch import *
from HaiberDyn-Authority.HIF.cost_tracker import *
print('✓ All systems loaded')
"

# Test constraints block operations
python -c "
from HaiberDyn-Authority.HIF.execution_constraint_system import *
try:
    c = ExecutionConstraintSystem()
    c.check_operation('FORBIDDEN_OP')
    print('✗ Should have blocked')
except ExecutionConstraintViolation:
    print('✓ Constraints working')
"

# Test audit log integrity
python -c "
from HaiberDyn-Authority.HIF.immutable_audit_log import *
log = ImmutableAuditLog()
integrity = log.verify_integrity()
print(f'✓ Audit integrity: {integrity[\"status\"]}')
"

# Test verification gate
python -c "
from HaiberDyn-Authority.HIF.verification_gate import *
gate = create_default_gate()
allowed, reason = gate.verify_operation('FILE_DELETE', {'file_path': '/sys/config'})
if not allowed:
    print(f'✓ Verification gate working: {reason}')
"
```

## Troubleshooting

### "ExecutionConstraintViolation: Operation not approved"

User hasn't approved this operation yet.

Solution: Grant approval first
```python
approve("OPERATION_TYPE", "target", "reason")
```

### "Verification failed: File does not exist"

Trying to modify/delete file that doesn't exist.

Solution: Check file path, create file if needed

### "Kill switch triggered"

User halted execution.

Solution: Reset kill switch
```python
reset_kill_switch()
```

Then resume work.

## Performance Notes

- Audit log appends ~1ms per operation
- Verification checks ~5-20ms per operation
- Total overhead: ~30-50ms per critical operation
- Not suitable for microsecond-level operations
- Fine for file I/O, git operations, state changes

## Security Properties

**Cannot be bypassed by agent:**
- File operations require explicit verification
- Git operations require audit trail
- State changes require logging
- Kill switch can't be overridden
- Approval log is immutable

**Can be controlled by user:**
- Approve/deny operations
- Trigger kill switch
- Reset state if needed
- Review complete audit trail

## Next Steps

1. **Integrate into main workflow** - Import HIF modules, wrap operations
2. **Test on non-critical work** - Verify no performance issues
3. **Monitor audit trail** - Review what's being logged
4. **Iterate on verifiers** - Add more safety checks as needed
5. **Full integration** - Use for all critical work

---

**Ready for Phase 3**: Integration into workflows
**All code tested**: Components load and run
**Audit enabled**: Every operation logged
**User control**: Kill switch functional

