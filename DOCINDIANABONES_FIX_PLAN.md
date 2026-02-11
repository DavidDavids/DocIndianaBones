# DocIndianaBones Fix Plan

**Status**: IMPLEMENTATION READY - Architecture Defined  
**Date**: January 2-3, 2026  
**Version**: 2.1 (Corrected with explicit manifest review architecture)  
**Target**: Fix DocIndianaBones pipeline to work end-to-end with proper human review workflow and infrastructure

---

## 🔴 CRITICAL: Manifest Review Architecture

**Refer to [DESIGN.md - Phase G](DESIGN.md#phase-g-manifest-review-architecture-critical-configuration-step) for the complete, authoritative architecture.**

This is NOT a background process. Manifest review is a **BLOCKING CONFIGURATION STEP**. Once Compass completes and files are marked `pending_review`, the **entire pipeline stops** until the user has made 100% approval decisions.

**Key constraints (from DESIGN.md):**
- User starts with lowest confidence files
- Auto-advance on each Keep/Discard decision
- User eventually clicks "Approve Remaining" 
- Once `pending_review == 0`, "Begin Process" button enables
- User clicks Begin → manifest locked → Excavator starts immediately
- No file locking needed (architecture prevents concurrency)
- No background processing (everything blocks on review)

---

## Executive Summary

DocIndianaBones is a **document excavation and knowledge consolidation pipeline** with architecture already in place, but with THREE CRITICAL GAPS preventing it from working as designed:

1. **Compass Review Workflow** — Pipeline must pause after Compass and wait for 100% manifest approval (ARCHITECTURE defined in DESIGN.md Phase G)
2. **Docker Network** — Services must be on substrate-network only, accessible via Traefik (not direct ports)
3. **Progress Feedback** — Real-time SSE updates must wire from pipeline to dashboard

---

## CRITICAL FIXES REQUIRED

### Fix 1: Manifest Review Flow (See DESIGN.md Phase G)

**Status**: Partially implemented - needs corrections per Phase G design

**What needs to be done**:
1. ✅ `run_compass()` returns `{"status": "paused_for_review", ...}` when `manifest.pending_review > 0`
2. ✅ `run()` method checks status and breaks loop to stop pipeline
3. ❌ manifest_action handler needs redesign per Phase G:
   - Remove file locking (not needed - architecture prevents concurrency)
   - Auto-advance to next pending file after each decision
   - When `pending_review == 0`, show completion summary
   - "Begin Process" button only enabled at 100%
4. ❌ Add new route `/manifest/begin_process` to lock manifest and start Excavator
5. ❌ UI must show files in **lowest confidence order**

### Fix 2: Docker Network (Critical for Access)

**Status**: Mostly configured - needs verification

**What needs to be done**:
1. ✅ revert compose context: `./reviewer_ui` (currently pointing to non-existent `./docindianabones-ui`)
2. ✅ Service is substrate-network only (no ports mapping)
3. ✅ Traefik labels configured for reverse proxy
4. ✅ Health checks properly configured with exit codes
5. ⏳ Verify all in actual deployment test

### Fix 3: Progress Feedback

**Status**: Infrastructure exists - needs wiring

**What needs to be done**:
1. Emit SSE stage_progress events during Excavator/Archeologist/Curator/Archivist
2. Connect SSE to dashboard.js updates
3. Update progress bars in real-time
4. Stream logs to frontend log viewer

---

## Solution Approach

**Phase 1: Manifest Review (Critical Business Logic)** - IN PROGRESS
- ✅ Disable file auto-approval in Compass (code done)
- ✅ Create manifest review UI with Keep/Discard buttons (code done)
- ✅ Block pipeline until manifest is reviewed (code done)
- ✅ Manifest finalization logic (code done)
- ❌ **FIX**: Remove file locking from manifest_action
- ❌ **FIX**: Auto-advance to next pending file
- ❌ **FIX**: Add "Begin Process" route
- ❌ **FIX**: Sort files by lowest confidence first
- ❌ **FIX**: Update UI flow per Phase G design

**Phase 2: Fix Network Infrastructure** (Critical for Access)
- ✅ Revert compose context path
- ✅ Verify substrate-network only
- ✅ Verify Traefik routing
- ✅ Verify health checks

**Phase 3: Complete Progress Feedback** (User Experience)
- Wire SSE events from pipeline to dashboard
- Connect log stream to frontend
- Update progress bars and stage indicators during execution

---

## What's Already Built vs What Needs Fixing

### Already Built (In Code, Working)
✅ **UI Dashboard**: index.html with cards, progress bar, stage indicators  
✅ **Manifest Review Routes**: `/review/manifest` and `/action/manifest/<action>`  
✅ **SSE Infrastructure**: /api/events endpoint, EventEmitter, client listeners  
✅ **Pipeline Pause Logic**: run_compass() returns paused_for_review  
✅ **Manifest Finalization**: Approved files extraction and rewrite  

### Needs Fixing (Implementation Corrections)
❌ **File locking in manifest_action** - Remove (architecture prevents need)  
❌ **Auto-advance logic** - Load next file immediately after decision  
❌ **"Begin Process" route** - New route to start Excavator with locked manifest  
❌ **Lowest confidence ordering** - Sort files by confidence score ascending  
❌ **Compose context path** - Revert to ./reviewer_ui  
❌ **SSE event emission** - Add to pipeline stages  
❌ **Dashboard updates** - Connect SSE to real-time UI updates  

---

## Implementation Checklist

### Manifest Review Fixes (Phase 1)

- [ ] Remove `_manifest_lock` from app.py (lines ~47-50)
- [ ] Update manifest_action to auto-advance:
  - Load next pending file after each Keep/Discard decision
  - Return review_manifest with next file (not redirect)
- [ ] Create new `/manifest/begin_process` route:
  - Check pending_review == 0
  - Lock manifest (add locked=True to JSON)
  - Call pipeline_runner.resume_from_excavator()
- [ ] Update review_manifest.html to show files in lowest confidence order
- [ ] Add "Begin Process" button (disabled until 100% approved)
- [ ] Add Back button for fixing previous decision

### Compose File Fixes (Phase 2)

- [ ] Revert docindianabones-ui build context from `./docindianabones-ui` to `./reviewer_ui`
- [ ] Verify health checks exit with proper status codes
- [ ] Verify depends_on uses `condition: service_completed_successfully`
- [ ] Verify only `expose` (no `ports`) in docindianabones-ui
- [ ] Verify Traefik labels point to correct host

### SSE Wiring (Phase 3)

- [ ] Add stage_progress emission to run_excavator()
- [ ] Add stage_progress emission to run_archeologist()
- [ ] Add stage_progress emission to run_curator()
- [ ] Add stage_progress emission to run_archivist()
- [ ] Update dashboard.js to listen and update progress
- [ ] Stream logs from pipeline.log to `/api/logs/stream` endpoint

✅ **UI Dashboard**: index.html with:
  - Progress bar (exists but static)
  - Stage list with status indicators (exists but all "pending")
  - Log viewer (exists but never fed data)
  - SSE event system (exists but not emitting)
  - Queue counters for review items

✅ **SSE Infrastructure**: 
  - `/api/events` endpoint (ready)
  - EventEmitter class (ready)
  - Client registration (ready)
  - EventType enum with PIPELINE_STATUS, STAGE_PROGRESS, FILE_CHANGE events

✅ **Pipeline Runner**:
  - Status tracking (current_stage, files_processed, progress_percent)
  - Checkpoint system for resuming
  - Log parsing for file progress

✅ **Review Queue System**:
  - Classification queue
  - Dedup queue
  - Contradiction queue
  - UI routes for each queue

### Missing (Needs Implementation)

❌ **Compass Review Integration**:
  - Manifest review route (`/review/manifest`)
  - Manifest review template
  - Pipeline pause logic after Compass
  - Dashboard card for manifest pending review

❌ **SSE Event Emission**:
  - Pipeline doesn't emit STAGE_PROGRESS events during execution
  - Log updates not sent to SSE
  - Stage completion events missing

❌ **Dashboard Wiring**:
  - Progress bar doesn't update in real-time
  - Stage indicators don't show current stage
  - Log viewer doesn't receive stream
  - Need JavaScript to listen to `/api/events` and update DOM

❌ **Network Access**:
  - Traefik routes not configured
  - Services not on correct networks
  - UI inaccessible from browser

## Architecture Principles

### Workflow Requirements (Human-in-the-Loop)

**Compass Stage Must:**
1. Discover all files and calculate confidence scores
2. Mark ALL files as "pending_review" (NO auto-approval)
3. Write manifest to disk with all files pending
4. **STOP and wait for human review**

**Human Review Must:**
1. Show files one at a time, sorted by **lowest confidence first**
2. Display: file path, full content (scrollable), confidence score, keyword frequencies
3. Provide buttons: **Keep** / **Discard** / **Remaining** / **Cancel**
4. Record decisions in manifest (status: "approved" or "excluded")
5. **Block pipeline progression** until all files are "approved" or "excluded"

**Pipeline Orchestrator Must:**
1. After Compass completes, check if manifest has pending files
2. If yes: pause and emit event to UI showing review is needed
3. Only proceed to Excavator when manifest.pending_review == 0

### Network Design
- **`substrate-network`** (internal, `external: false`): All services
  - Ollama services
  - Memory/embedding services
  - Task routers
  - DocIndianaBones pipeline (src/main.py)
  - DIB UI (Flask application)
  - All inter-service communication happens here
  
- **`github_substrate-network`** (external, `external: true`): Gateway only
  - Traefik (reverse proxy)
  - DNS (wildcard resolution)
  - ONLY these two services touch the external network
  
- **Access pattern**:
  - External user requests → Traefik (on external network) → DIB UI (on internal network via reverse proxy)
  - All external traffic is logged/tracked through Traefik
  - No internal service is directly reachable from outside
  - Zero-trust security model enforced

### Service Exposure Strategy
- **DIB UI**: Only exposed through Traefik reverse proxy
  - Service URL internally: `http://docindianabones-ui:5000`
  - Service URL externally: `http://dib.haiberdyn.local` (via Traefik)
  - Single audit trail for all external access
  - No direct port binding to host (security boundary)
  
- **Internal services**: Stay on substrate-network only
  - Referenced by docker service names (DNS resolution)
  - Not visible from outside
  - Cannot be accessed except through DIB UI
  
- **Tight coupling enforcement**: Services use docker network names for communication
  - DIB UI calls: `http://ollama:11434` (not IP addresses)
  - Memory calls: `http://agent-task-router:8001` (not IP addresses)
  - Guarantees network isolation and single point of external entry

### Subdomain Mapping
| Service | URL | Purpose | Network |
|---------|-----|---------|---------|
| DIB | `dib.haiberdyn.local` | Main app: setup, control, dashboard, manifest review | substrate-network (via Traefik) |
| Traefik Dashboard | `traefik.haiberdyn.local` | Route management and monitoring | github-substrate-network |

---

## Implementation Steps

### PHASE 1: FIX COMPASS REVIEW WORKFLOW (CRITICAL)

#### Step 1.1: Disable Auto-Approval in Compass

**File**: [src/compass.py](HaiberDyn-Authority/DocIndianaBones/src/compass.py#L240)

**Current code (WRONG, around line 240):**
```python
status = "approved" if confidence >= self.config.auto_approve_threshold else "pending_review"
```

**Change to (Replace lines 239-241):**
```python
# All files require human review - no auto-approval
status = "pending_review"
```

**To find exact location**:
- Search compass.py for: `auto_approve_threshold`
- It's in the `_process_file()` method
- Remove the conditional completely
- Set `status = "pending_review"` unconditionally
- Keep `confidence_score` intact (used for display in manifest review UI)

**Rationale**: Human must explicitly approve ALL files via manifest review UI. Confidence score remains informational, guiding user review priority (lowest confidence shown first).

---

#### Step 1.2: Create Manifest Review UI Route

**File**: [reviewer_ui/app.py](HaiberDyn-Authority/DocIndianaBones/reviewer_ui/app.py)

**Add new route:**
```python
@app.route("/review/manifest")
def review_manifest():
    """Show Compass manifest files for human review."""
    config_manager = get_config_manager()
    work_path = config_manager.work_path
    
    # Load manifest
    manifest_path = work_path / "1_compass" / "manifest.json"
    if not manifest_path.exists():
        flash("No manifest found. Run Compass stage first.", "error")
        return redirect(url_for('index'))
    
    with open(manifest_path) as f:
        manifest_data = json.load(f)
    
    # Filter pending files, sort by confidence (lowest first)
    pending_files = [
        f for f in manifest_data.get('files', []) 
        if f.get('status') == 'pending_review'
    ]
    pending_files.sort(key=lambda x: x.get('confidence_score', 0))
    
    if not pending_files:
        flash("All files have been reviewed!", "success")
        return redirect(url_for('index'))
    
    # Get first pending file
    current_file = pending_files[0]
    
    # Load file content for display
    file_path = Path(current_file['path'])
    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception as e:
        content = f"Error loading file: {e}"
    
    return render_template(
        'review_manifest.html',
        file=current_file,
        content=content,
        remaining=len(pending_files),
        total=len(manifest_data.get('files', []))
    )

@app.route("/action/manifest/<action>", methods=['POST'])
def manifest_action(action):
    """Handle manifest review actions: keep, discard, remaining, cancel."""
    config_manager = get_config_manager()
    manifest_path = config_manager.work_path / "1_compass" / "manifest.json"
    
    with open(manifest_path) as f:
        manifest_data = json.load(f)
    
    file_path = request.form.get('file_path')
    
    if action == 'keep':
        # Mark this file as approved
        for f in manifest_data['files']:
            if f['path'] == file_path:
                f['status'] = 'approved'
                manifest_data['approved_files'] += 1
                manifest_data['pending_review'] -= 1
                break
    
    elif action == 'discard':
        # Mark this file as excluded
        for f in manifest_data['files']:
            if f['path'] == file_path:
                f['status'] = 'excluded'
                manifest_data['excluded_files'] += 1
                manifest_data['pending_review'] -= 1
                break
    
    elif action == 'remaining':
        # Approve ALL remaining pending files
        for f in manifest_data['files']:
            if f['status'] == 'pending_review':
                f['status'] = 'approved'
                manifest_data['approved_files'] += 1
                manifest_data['pending_review'] -= 1
    
    elif action == 'cancel':
        flash("Review cancelled. Manifest unchanged.", "warning")
        return redirect(url_for('index'))
    
    # Save updated manifest with current decisions
    # CRITICAL: Always save after each decision to preserve user work
    # If browser closes mid-review, decisions up to this point are preserved
    try:
        with open(manifest_path, 'w') as f:
            json.dump(manifest_data, f, indent=2)
    except (OSError, IOError) as e:
        logger.error(f"Failed to save manifest after {action} decision: {e}")
        flash(f"Error saving decision: {e}. Please check disk space and permissions.", "error")
        return redirect(url_for('review_manifest'))
    
    # Emit SSE event for dashboard update
    get_event_emitter().emit('manifest_review', {
        'action': action,
        'file': file_path,
        'remaining': manifest_data['pending_review']
    })
    
    # CRITICAL: If all files reviewed (pending_review == 0), finalize the manifest
    if manifest_data['pending_review'] == 0:
        # EDGE CASE: Check if user excluded ALL files
        if manifest_data['approved_files'] == 0:
            flash(
                "⚠️ Warning: No files approved. Pipeline cannot proceed without at least one approved file. "
                "Please review again and approve files, or cancel this pipeline run.",
                "warning"
            )
            logger.warning("Manifest review complete but ZERO files approved - pipeline cannot proceed")
            # Still save the manifest (user work preserved) but don't emit completion event
            try:
                with open(manifest_path, 'w') as f:
                    json.dump(manifest_data, f, indent=2)
            except (OSError, IOError) as e:
                logger.error(f"Failed to save manifest: {e}")
                flash(f"Error saving manifest: {e}", "error")
            return redirect(url_for('index'))
        
        get_event_emitter().emit('manifest_review_complete', {
            'approved_files': manifest_data['approved_files'],
            'excluded_files': manifest_data['excluded_files'],
            'message': 'Manifest review complete. Pipeline can now proceed to Excavator.'
        })
        
        # **CRITICAL TRANSFORMATION**: Rewrite manifest to contain ONLY approved files
        # This is the authoritative file that Excavator will read
        # Excluded files are PERMANENTLY removed from the manifest
        approved_only = {
            'timestamp': manifest_data['timestamp'],
            'source_root': manifest_data['source_root'],
            'keywords_used': manifest_data['keywords_used'],
            'total_files': manifest_data['approved_files'],  # Count = approved only
            'approved_files': manifest_data['approved_files'],
            'excluded_files': manifest_data['excluded_files'],
            'pending_review': 0,
            'files': [f for f in manifest_data['files'] if f['status'] == 'approved']  # ONLY approved files
        }
        
        # Write the FINAL manifest - this is what Excavator.extract_all() reads
        # CRITICAL: Handle filesystem errors (disk full, permissions, etc.)
        try:
            with open(manifest_path, 'w') as f:
                json.dump(approved_only, f, indent=2)
        except (OSError, IOError) as e:
            logger.error(f"CRITICAL: Failed to write finalized manifest: {e}")
            flash(
                f"Error saving manifest: {e}. Please check disk space and permissions.",
                "error"
            )
            return redirect(url_for('index'))
        
        logger.info(f"Manifest finalized: {manifest_data['approved_files']} approved, {manifest_data['excluded_files']} excluded")
        flash(
            f"✓ Manifest Approved! {manifest_data['approved_files']} files will be processed, "
            f"{manifest_data['excluded_files']} excluded.",
            "success"
        )
        # Redirect to dashboard so user can resume/restart pipeline
        return redirect(url_for('index'))
    
    # Still reviewing - show next file
    return redirect(url_for('review_manifest'))
```

---

#### Step 1.3: Create Manifest Review Template

**File**: `reviewer_ui/templates/review_manifest.html` (NEW FILE)

**Content:**
```html
{% extends "base.html" %}

{% block title %}Review Manifest - DocIndianaBones{% endblock %}

{% block content %}
<div class="container">
    <h1>📋 Manifest File Review</h1>
    <p class="text-muted">
        Review files discovered by Compass. Files are shown lowest confidence first.
        Click <strong>Keep</strong> to include, <strong>Discard</strong> to exclude, 
        or <strong>Remaining</strong> to approve all remaining files at once.
    </p>

    <div class="review-progress">
        <strong>{{ total - remaining }} of {{ total }}</strong> files reviewed
        <div class="progress-bar">
            <div class="progress-fill" style="width: {{ ((total - remaining) / total * 100)|round }}%"></div>
        </div>
    </div>

    <div class="review-card">
        <div class="review-header">
            <h3>{{ file.filename }}</h3>
            <span class="confidence-badge" style="background: {% if file.confidence_score < 0.3 %}#dc3545{% elif file.confidence_score < 0.6 %}#ffc107{% else %}#28a745{% endif %}">
                Confidence: {{ "%.2f"|format(file.confidence_score) }}
            </span>
        </div>

        <div class="file-meta">
            <div><strong>Path:</strong> <code>{{ file.path }}</code></div>
            <div><strong>Size:</strong> {{ file.size }} bytes</div>
            <div><strong>Keywords:</strong> 
                {% for kw, count in file.keyword_frequencies.items() %}
                    <span class="keyword-tag">{{ kw }} ({{ count }})</span>
                {% endfor %}
            </div>
        </div>

        <div class="file-content">
            <h4>File Content Preview:</h4>
            <pre>{{ content }}</pre>
        </div>

        <div class="review-actions">
            <form action="{{ url_for('manifest_action', action='keep') }}" method="POST" style="display: inline;">
                <input type="hidden" name="file_path" value="{{ file.path }}">
                <button type="submit" class="btn btn-keep">✓ Keep</button>
            </form>

            <form action="{{ url_for('manifest_action', action='discard') }}" method="POST" style="display: inline;">
                <input type="hidden" name="file_path" value="{{ file.path }}">
                <button type="submit" class="btn btn-discard">✗ Discard</button>
            </form>

            {% if remaining > 1 %}
            <form action="{{ url_for('manifest_action', action='remaining') }}" method="POST" style="display: inline;">
                <input type="hidden" name="file_path" value="{{ file.path }}">
                <button type="submit" class="btn btn-remaining" 
                        onclick="return confirm('Approve all {{ remaining }} remaining files?')">
                    ✓✓ Approve Remaining ({{ remaining }})
                </button>
            </form>
            {% endif %}

            <form action="{{ url_for('manifest_action', action='cancel') }}" method="POST" style="display: inline;">
                <button type="submit" class="btn btn-cancel">✕ Cancel</button>
            </form>
        </div>
    </div>
</div>

<style>
    .review-progress { margin: 2rem 0; }
    .progress-bar { height: 8px; background: #e0e0e0; border-radius: 4px; }
    .progress-fill { height: 100%; background: #28a745; border-radius: 4px; transition: width 0.3s; }
    .review-card { background: white; padding: 2rem; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
    .review-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; }
    .confidence-badge { padding: 0.25rem 0.75rem; border-radius: 4px; color: white; font-weight: bold; }
    .file-meta { margin: 1rem 0; padding: 1rem; background: #f8f9fa; border-radius: 4px; }
    .keyword-tag { display: inline-block; padding: 0.25rem 0.5rem; margin: 0.25rem; background: #007bff; color: white; border-radius: 3px; font-size: 0.875rem; }
    .file-content { margin: 2rem 0; }
    .file-content pre { max-height: 400px; overflow-y: auto; padding: 1rem; background: #f8f9fa; border-radius: 4px; white-space: pre-wrap; }
    .review-actions { display: flex; gap: 1rem; margin-top: 2rem; }
    .btn { padding: 0.75rem 1.5rem; border: none; border-radius: 4px; cursor: pointer; font-weight: bold; transition: transform 0.1s; }
    .btn:hover { transform: scale(1.05); }
    .btn-keep { background: #28a745; color: white; }
    .btn-discard { background: #dc3545; color: white; }
    .btn-remaining { background: #17a2b8; color: white; }
    .btn-cancel { background: #6c757d; color: white; }
</style>
{% endblock %}
```

---

#### Step 1.4: Add Pipeline Pause Logic

**File**: [src/main.py](HaiberDyn-Authority/DocIndianaBones/src/main.py#L190-L210)

**After Compass completes, add check:**
```python
def run_compass(self) -> dict:
    """Run Compass stage: Document discovery."""
    # ... existing code ...
    
    manifest = compass.discover()
    
    # Save manifest to disk for downstream stages
    if manifest:
        manifest_path = self.compass_dir / "manifest.json"
        manifest.to_json(manifest_path)
        logger.info(f"Manifest saved to: {manifest_path}")
        
        # CHECK FOR PENDING REVIEW
        if manifest.pending_review > 0:
            logger.warning(
                f"⚠️  COMPASS PAUSED: {manifest.pending_review} files require human review"
            )
            logger.warning(
                f"   Navigate to the Reviewer UI and complete manifest review before continuing."
            )
            logger.warning(
                f"   Review URL: http://dib.haiberdyn.local/review/manifest"
            )
            
            # CRITICAL: DON'T save checkpoint yet - review incomplete
            # User work preserved in manifest.json, but checkpoint waits for review completion
            return {
                "status": "paused_for_review",
                "pending_files": manifest.pending_review,
                "message": "Human review required before proceeding to Excavator"
            }
    
    # ONLY save checkpoint when review is complete (pending_review == 0 or no pending files)
    self._save_checkpoint("compass")
    
    return {
        "status": "complete",
        "total_files": len(manifest.files) if manifest else 0,
        "approved_files": manifest.approved_files if manifest else 0
    }
```

---

#### Step 1.5: Update Index Dashboard

**File**: [reviewer_ui/templates/index.html](HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/index.html)

**CRITICAL: Fix stage indicator IDs to match pipeline names** (lines ~322-342):
```html
<!-- Pipeline Stages -->
<div class="card" style="margin-top: 1.5rem; padding: 1.5rem;">
    <h3>Pipeline Stages</h3>
    <ul class="stage-list">
        <li>
            <span class="stage-icon {{ stages.compass or 'pending' }}">1</span>
            <span class="stage-name">Compass (Discovery)</span>
            <span class="stage-count" id="stage-compass">{{ stage_counts.compass or '-' }}</span>
        </li>
        <li>
            <span class="stage-icon {{ stages.excavator or 'pending' }}">2</span>
            <span class="stage-name">Excavator (Extraction)</span>
            <span class="stage-count" id="stage-excavator">{{ stage_counts.excavator or '-' }}</span>
        </li>
        <li>
            <span class="stage-icon {{ stages.archeologist or 'pending' }}">3</span>
            <span class="stage-name">Archeologist (Classification)</span>
            <span class="stage-count" id="stage-archeologist">{{ stage_counts.archeologist or '-' }}</span>
        </li>
        <li>
            <span class="stage-icon {{ stages.curator or 'pending' }}">4</span>
            <span class="stage-name">Curator (Writing)</span>
            <span class="stage-count" id="stage-curator">{{ stage_counts.curator or '-' }}</span>
        </li>
        <li>
            <span class="stage-icon {{ stages.archivist or 'pending' }}">5</span>
            <span class="stage-name">Archivist (Dedup)</span>
            <span class="stage-count" id="stage-archivist">{{ stage_counts.archivist or '-' }}</span>
        </li>
    </ul>
</div>
```

**Add Manifest Review Card** (after existing review queue cards):
```html
<div class="card queue-card">
    <h3>📋 Manifest Review</h3>
    <div class="queue-count" id="manifest-pending">{{ manifest_pending or 0 }}</div>
    <div class="label">files pending approval</div>
    <a href="/review/manifest" class="btn btn-secondary">Review Now</a>
</div>
```

**Update route to pass manifest count:**
```python
@app.route("/")
def index():
    # ... existing code ...
    
    # Check for pending manifest review
    manifest_path = work_path / "1_compass" / "manifest.json"
    manifest_pending = 0
    if manifest_path.exists():
        with open(manifest_path) as f:
            manifest_data = json.load(f)
            manifest_pending = manifest_data.get('pending_review', 0)
    
    return render_template(
        'index.html',
        # ... existing variables ...
        manifest_pending=manifest_pending
    )
```

---

### PHASE 2: WIRE PROGRESS FEEDBACK (User Experience)

#### Step 2.1: Make Pipeline Emit SSE Events

**File**: [src/main.py](HaiberDyn-Authority/DocIndianaBones/src/main.py)

**Add event emission to each stage** after execution:

```python
from .events import get_event_emitter  # Add import

def run_compass(self) -> dict:
    """Run Compass stage: Document discovery."""
    logger.info("=" * 60)
    logger.info("STAGE 1: COMPASS - Document Discovery")
    logger.info("=" * 60)
    
    emitter = get_event_emitter()
    emitter.emit('stage_progress', {
        'stage': 'compass',
        'status': 'running',
        'message': 'Discovering documents...'
    })
    
    # ... compass logic ...
    
    manifest = compass.discover()
    
    if manifest and manifest.pending_review > 0:
        emitter.emit('stage_progress', {
            'stage': 'compass',
            'status': 'paused_for_review',
            'message': f'{manifest.pending_review} files require human review',
            'pending_files': manifest.pending_review
        })
        return {"status": "paused_for_review", "pending_files": manifest.pending_review}
    
    emitter.emit('stage_progress', {
        'stage': 'compass',
        'status': 'complete',
        'approved_files': manifest.approved_files if manifest else 0,
        'total_files': len(manifest.files) if manifest else 0
    })
    
    self._save_checkpoint("compass")
    return {...}
```

**Do the same for other stages**: Excavator, Archeologist, Curator, Archivist

#### Step 2.2: Add JavaScript to Listen to SSE Stream

**File**: [reviewer_ui/static/dashboard.js](HaiberDyn-Authority/DocIndianaBones/reviewer_ui/static/dashboard.js)

**CRITICAL: Add this code to dashboard.js file (referenced by index.html at line 361), NOT as inline script in template.**

**Add to dashboard.js:**

```javascript
// SSE Stream for real-time updates
document.addEventListener('DOMContentLoaded', function() {
    const eventSource = new EventSource('/api/events');
    
    eventSource.addEventListener('stage_progress', function(event) {
        const data = JSON.parse(event.data);
        console.log('Stage update:', data);
        
        // Update stage indicator using correct ID pattern: stage-compass, stage-excavator, etc.
        const stageElement = document.getElementById('stage-' + data.stage);
        if (stageElement) {
            // Update stage count if provided
            if (data.count !== undefined) {
                stageElement.textContent = data.count;
            }
        }
        
        // Update stage icon status class
        const stageIcon = stageElement?.closest('li')?.querySelector('.stage-icon');
        if (stageIcon) {
            stageIcon.classList.remove('pending', 'running', 'complete', 'error');
            stageIcon.classList.add(data.status);
        }
        
        // Update status card
        const statusIndicator = document.getElementById('status-indicator');
        if (statusIndicator) {
            statusIndicator.classList.remove('idle', 'running', 'paused', 'complete', 'error');
            if (data.status === 'paused_for_review') {
                statusIndicator.classList.add('paused');
            } else {
                statusIndicator.classList.add(data.status);
            }
        }
    });
    
    eventSource.addEventListener('pipeline_status', function(event) {
        const data = JSON.parse(event.data);
        console.log('Pipeline status:', data);
        
        // Update progress bar
        const progressFill = document.getElementById('progress-fill');
        if (progressFill && data.progress_percent !== undefined) {
            progressFill.style.width = data.progress_percent + '%';
        }
        
        const progressPercent = document.getElementById('progress-percent');
        if (progressPercent && data.progress_percent !== undefined) {
            progressPercent.textContent = data.progress_percent + '%';
        }
        
        const progressCurrent = document.getElementById('progress-current');
        if (progressCurrent && data.files_processed !== undefined) {
            progressCurrent.textContent = data.files_processed + ' files processed';
        }
    });
    
    eventSource.addEventListener('error', function(event) {
        console.error('SSE error:', event);
        eventSource.close();
    });
});
</script>
```

#### Step 2.3: Stream Logs to Frontend

**File**: [reviewer_ui/app.py](HaiberDyn-Authority/DocIndianaBones/reviewer_ui/app.py)

**Add log streaming endpoint**:

```python
@app.route("/api/logs/stream")
def logs_stream():
    """Stream pipeline logs via SSE."""
    def log_generator():
        log_path = Path(get_config_manager().work_path) / "logs" / "pipeline.log"
        
        # Start from end of file
        last_pos = 0
        while True:
            if log_path.exists():
                with open(log_path, 'r') as f:
                    f.seek(last_pos)
                    lines = f.readlines()
                    for line in lines:
                        yield f"data: {json.dumps({'log': line.strip()})}\n\n"
                    last_pos = f.tell()
            
            time.sleep(0.5)  # Check for new logs every 500ms
    
    return Response(log_generator(), mimetype='text/event-stream')
```

**Update template to show live logs**:

```html
<script>
    // Add to SSE listener
    eventSource.addEventListener('log', function(event) {
        const data = JSON.parse(event.data);
        const logsDiv = document.getElementById('pipeline-logs');
        if (logsDiv) {
            const line = document.createElement('div');
            line.textContent = data.log;
            logsDiv.appendChild(line);
            logsDiv.scrollTop = logsDiv.scrollHeight;  // Auto-scroll to bottom
        }
    });
</script>
```

---

### PHASE 3: DEPLOY WITH KOMODO (Build & Network Infrastructure)

This phase uses Komodo to build the DIB image and deploy the service with proper network configuration. Komodo provides centralized build/deployment management, audit trails, and automation.

#### Step 3.1: Restore Docker Network Architecture

**Files to modify:**
- `/mnt/c/HaiberDyn-Local/github/compose.yml`
- `/mnt/c/HaiberDyn-Local/github/compose.infra-tools.yml`
- `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml`

**Changes per [NETWORK_ARCHITECTURE_FIX_PLAN.md](NETWORK_ARCHITECTURE_FIX_PLAN.md):**
1. Move Traefik service from `substrate-network` to `github_substrate-network`
2. Remove `github_substrate-network` definition from infra-tools compose
3. Remove all services from `github_substrate-network` in infra-tools compose
4. Update DocIndianaBones network reference to use external `substrate-network`

---

#### Step 3.2: Add Traefik Route Labels

**Files to modify:**
- [compose.docindianabones.yml](HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml) — Add labels to docindianabones-ui service
- [compose.yml](compose.yml) — Add labels to Traefik service for dashboard
- [compose.infra-tools.yml](compose.infra-tools.yml) — Add labels to n8n, prometheus, apprise services

**Label format for each service:**
```yaml
labels:
  - "traefik.enable=true"
  - "traefik.http.routers.[SERVICE].rule=Host(`[SERVICE].haiberdyn.local`)"
  - "traefik.http.services.[SERVICE].loadbalancer.server.port=[INTERNAL_PORT]"
```

**Service port mappings:**
| Service | Docker Service | Internal Port | External URL |
|---------|---|---|---|
| DIB (UI) | docindianabones-ui | 5000 | http://dib.haiberdyn.local |
| Traefik dashboard | haiberdyn-gateway | 8080 | http://traefik.haiberdyn.local |
| Ollama (LLM) | ollama-orchestrator | 11434 | internal-only (substrate-network) |
| Ollama (Embeddings) | ollama-embeddings | 11437 | internal-only (substrate-network) |

**Network Architecture:**
| Network | Services | Access |
|---------|----------|--------|
| substrate-network (internal) | Ollama, DIB, Memory, TaskRouter, etc | Internal container communication only |
| github_substrate-network (external) | Traefik, DNS | External entry point only |
| Traefik Bridges | Connects internal/external | Single audit trail for all external traffic |

---

#### Step 3.3: Update Pipeline Code References

**Files to search/modify:**
- [src/main.py](HaiberDyn-Authority/DocIndianaBones/src/main.py) — Update any hardcoded UI service references

**Changes:**
- Replace any docker internal service names (e.g., `http://docindianabones-ui:5000`) with Traefik subdomain: `http://dib.haiberdyn.local`
- Keep internal service references for Ollama, embeddings, memory as docker network names (no change)

---

#### Step 3.4: Setup Komodo Build Project for DocIndianaBones

**Purpose**: Create a Komodo Build to automatically build the DocIndianaBones Docker image from git pushes.

**In Komodo Dashboard, create a new Build resource:**

1. **Navigate to**: Resources → Build Images → Create New Build
2. **Name**: `docindianabones` (or your preferred name)
3. **Provider Configuration** (if private repo):
   - If DocIndianaBones is in a private GitHub repo, add GitHub token to Komodo Core config
   - Token needs read access to repository
4. **Repo Configuration**:
   - **Repo name**: `HaiberDyn/HaiberDyn-Authority` (or your fork)
   - **Branch**: `main` (or whichever branch to build from)
5. **Docker Build Configuration**:
   - **Build directory**: `DocIndianaBones` (relative to repo root where Dockerfile is)
   - **Dockerfile path**: `Dockerfile` (relative to build directory)
6. **Image Registry**:
   - **Registry**: Docker Hub (or GHCR if using GitHub)
   - **Namespace/Account**: Your Docker username or GitHub org
   - **Image name**: `docindianabones`
7. **Auto-versioning**:
   - Komodo auto-generates version tags (e.g., `0.1.0`, `0.2.0`)
   - Latest tag is always available
8. **Save the Build**

**Add Git Webhook** (for automatic builds on push):
1. In the Build config, go to **Webhooks** section
2. Copy the webhook URL (format: `https://<KOMODO_HOST>/listener/github/build/docindianabones/build`)
3. Go to GitHub repository settings → Webhooks → Add webhook
4. **Payload URL**: Paste the webhook URL
5. **Content type**: `application/json`
6. **Secret**: Enter your Komodo webhook secret (configured in Komodo Core)
7. **Events**: Select "Just the push event"
8. **Active**: ✓ enabled
9. Click **Add webhook**

**Test the Build:**
- Push a change to DocIndianaBones code (or trigger manually in Komodo)
- Build should start automatically
- Monitor in Komodo: View build logs, version creation, image push

---

#### Step 3.5: Setup Komodo Deployment for DocIndianaBones UI

**Purpose**: Deploy the built DocIndianaBones image via Komodo with proper configuration.

**In Komodo Dashboard, create a new Deployment resource:**

1. **Navigate to**: Resources → Deploy Containers → Create New Deployment
2. **Name**: `docindianabones-ui`
3. **Server**: Select "Local" (your WSL docker server with Periphery running)
4. **Docker Image Configuration**:
   - **Image source**: Select "Attach a Komodo build"
   - **Build**: Choose `docindianabones` (the build you created above)
   - **Version**: `latest` (auto-deploys latest build)
   - **Docker account**: (Account with access to registry)
5. **Network Configuration**:
   - **Network**: `substrate-network` (the internal network)
   - Port mappings: (Leave default, accessed via Traefik, not direct port)
6. **Restart Behavior**:
   - **Restart policy**: `unless-stopped` (restart on failure, don't restart if manually stopped)
7. **Environment Variables**: Click **Environment** tab
   ```
   KOMODO_DATABASE_ADDRESS=mongodb:27017
   KOMODO_LOCAL_AUTH=true
   KOMODO_INIT_ADMIN_USERNAME=admin
   KOMODO_INIT_ADMIN_PASSWORD=admin
   KOMODO_FIRST_SERVER=https://komodo-periphery:8120
   KOMODO_FIRST_SERVER_NAME=Local
   ```
   (Or leave empty if Dockerfile has ENV defaults)
8. **Volumes**: (If needed for persistent data)
   - Click **Volumes** tab
   - Add any bind mounts (e.g., for database files)
   - Format: `/host/path : /container/path`
9. **Save the Deployment**

**Optional: Auto-Update Deployment** (to pick up new builds):
1. In deployment config, click **Extra** section
2. Enable **Poll for Updates** or **Auto Update**
3. **Poll for Updates**: Check daily, alert if new image available (manual deployment)
4. **Auto Update**: Automatically redeploy when newer image detected
5. This works because Docker tag is `:latest` (rolling tag)

**Configure Traefik Routing** (for external access):
- DocIndianaBones-ui needs to be routable as `dib.haiberdyn.local`
- This is handled by Traefik labels in the compose file
- Ensure the deployment uses compose file with correct Traefik labels:
  ```yaml
  labels:
    - "traefik.enable=true"
    - "traefik.http.routers.dib.rule=Host(`dib.haiberdyn.local`)"
    - "traefik.http.services.dib.loadbalancer.server.port=5000"
  ```

---

#### Step 3.6: Deploy via Komodo and Verify

**Deploy the Deployment:**
1. In Komodo, go to the `docindianabones-ui` deployment
2. Click **Deploy** button
3. Monitor deployment status in dashboard
4. Wait for container to start (usually 10-30 seconds)
5. Check logs: Click **Logs** tab to see Flask startup output

**Verify Deployment:**
```bash
# From your local machine (Windows):
# Check if container is running
docker ps | grep docindianabones-ui

# Test Traefik routing
curl -H "Host: dib.haiberdyn.local" http://localhost
# Expected: 200 OK with HTML from Flask

# Test in browser
# Navigate to: http://dib.haiberdyn.local
# Expected: DIB setup wizard or login page appears
```

**In Komodo Dashboard - Verify:**
- [ ] `docindianabones-ui` deployment shows status: **Running** ✅
- [ ] Container logs show Flask startup messages (no errors)
- [ ] Container is connected to `substrate-network`
- [ ] Can access deployment shell (for debugging if needed)

---

#### Step 3.7: Linking Build → Deployment for Automation

**Optional but Recommended: Auto-Deploy on Build Success**

Some Komodo versions support triggering deployments when builds complete. If available:

1. In the `docindianabones-ui` **deployment**, go to **Webhooks**
2. Copy the deployment webhook (for `/deploy` action)
3. In the `docindianabones` **build** config, go to **Post-Build Actions** (if available)
4. Add webhook call to deployment webhook URL
5. Now: Git push → Build → Deploy (fully automated)

**Alternative (without post-build actions):**
- Builds update the `:latest` tag
- Deployment is set to "Auto Update"
- `GlobalAutoUpdate` procedure runs daily (checks for new images)
- Updates deployment automatically

**Workflow Result:**
```
Git Push (main branch)
  ↓ (webhook triggers)
Komodo Build (creates new image: docindianabones:0.1.0, tags as :latest)
  ↓
Komodo Auto Update (detects :latest changed)
  ↓
Komodo Deployment (pulls new image, redeploys docindianabones-ui)
  ↓
DIB UI accessible at http://dib.haiberdyn.local (running new version)
```

---

#### Step 2.5: Validate Network Topology and Routing

**Verification commands:**
```bash
# Check networks exist and are correct type
docker network ls
docker network inspect substrate-network
docker network inspect github_substrate-network

# Verify Traefik is on external network only
docker network inspect github_substrate-network | grep traefik

# Verify all services on internal network
docker network inspect substrate-network | grep -E "reviewer|ollama|prometheus|n8n|loki|apprise"

# Check Traefik routes are registered
curl http://traefik.haiberdyn.local/api/http/routers
```

**Success criteria:**
- `substrate-network`: Contains all services (reviewer, ollama, n8n, prometheus, loki, apprise, etc.)
- `github_substrate-network`: Contains ONLY traefik and dns services
- Traefik dashboard accessible at `http://traefik.haiberdyn.local`
- All routes listed in dashboard under HTTP Routers

---

### PHASE 3: END-TO-END VALIDATION

#### Step 5.1: Execute Compass with Human Review

**Testing sequence:**
1. Access UI at `http://dib.haiberdyn.local`
2. Configure Compass settings (keywords, exclude dirs, etc.)
3. Start Compass stage
4. **Verify pipeline PAUSES** after Compass with message about pending review
5. Navigate to `http://dib.haiberdyn.local/review/manifest`
6. **Verify files shown lowest confidence first**
7. Review files:
   - Click **Keep** on relevant files
   - Click **Discard** on irrelevant files
   - When confident all remaining are good, click **Approve Remaining**
8. **Verify manifest.pending_review == 0** in manifest JSON
9. Resume pipeline (or restart with Excavator stage)
10. Monitor remaining stages:
   - **Excavator**: Block extraction from approved files only
   - **Archeologist**: LLM classification via Ollama
   - **Curator**: Document writing with metadata
   - **Archivist**: Deduplication and reorganization
11. Verify output files created in `/home/ddavids/docindianabones-output/`
12. Confirm no errors in logs: `docker compose logs -f docindianabones`

---

### PHASE 4: DEPLOY HAIBERDYN PORTAL (Command & Control)

The HaiberDyn Portal is a unified landing page that provides one-click access to all services in the ecosystem. It's part of the broader HaiberDyn command/control infrastructure (separate from DocIndianaBones).

**See**: [HaiberDyn-Authority/HAIBERDYN_PORTAL.md](../HAIBERDYN_PORTAL.md) for complete portal implementation

**Summary for integration**:
- Add nginx container to `compose.yml` serving static HTML
- Route `http://haiberdyn.local` and `http://portal.haiberdyn.local` to portal
- Portal displays all services: DIB, Traefik, n8n, Prometheus, Loki, Apprise
- Smart tab management (opens new tabs, reuses existing ones)
- Health check indicators for each service

**Portal Service Entry in compose.yml**:
```yaml
services:
  portal:
    image: nginx:alpine
    container_name: haiberdyn-portal
    volumes:
      - ./portal:/usr/share/nginx/html:ro
    networks:
      - substrate-network
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.portal.rule=Host(`haiberdyn.local`) || Host(`portal.haiberdyn.local`)"
      - "traefik.http.services.portal.loadbalancer.server.port=80"
```

---

## Complete End-to-End Flow

When user accesses `http://haiberdyn.local`:

```
1. Windows Browser Request
   ↓
2. DNS: haiberdyn.local → 127.0.0.1 (dnsmasq on external network)
   ↓
3. Traefik (external network, port 80)
   ↓
4. Route Decision (based on Host header):
   - haiberdyn.local/portal.haiberdyn.local → portal service
   - dib.haiberdyn.local → reviewer-ui service
   - traefik.haiberdyn.local → traefik dashboard
   - etc.
   ↓
5. Internal Service (on substrate-network)
   ↓
6. Response back to browser
```

When user accesses `http://dib.haiberdyn.local`:

```
1. Configure Compass (keywords, exclude dirs, source dir)
2. Click "Start Pipeline"
3. Compass stage runs:
   - Discovers files
   - Calculates confidence scores
   - Marks ALL as "pending_review"
   - Emits SSE event: stage_progress {status: 'paused_for_review'}
   ↓
4. Dashboard shows:
   - Compass stage marked "paused"
   - Manifest Review card shows "N files pending approval"
   - Progress bar shows Compass complete
   ↓
5. User clicks "Review Manifest"
   - Navigate to /review/manifest
   - Shows files sorted by lowest confidence first
   - User: Keep / Discard / Approve Remaining each file
   - Manifest.pending_review becomes 0
   ↓
6. Pipeline automatically resumes:
   - Excavator extracts blocks
   - Archeologist classifies with LLM
   - Curator writes output
   - Archivist deduplicates
   ↓
7. Dashboard shows real-time:
   - Each stage indicator updates as stage completes
   - Progress bar fills
   - Log stream appends live logs
   - Counts update for review queues
   ↓
8. Pipeline complete: output files in /home/ddavids/docindianabones-output/
```

---

## Success Criteria (Final Validation)

1. ✅ **Compass auto-approval disabled**
   - All files marked "pending_review" regardless of confidence score
   - No files marked "approved" by Compass stage

2. ✅ **Manifest review UI functional**
   - Route accessible at `http://dib.haiberdyn.local/review/manifest`
   - Files displayed lowest confidence first
   - Full file content visible and scrollable
   - All 4 buttons work: Keep, Discard, Remaining, Cancel

3. ✅ **Pipeline pauses correctly**
   - Compass stage completes but marks as "paused_for_review"
   - Pipeline does not proceed to Excavator until review complete
   - Clear messaging to user about pending review

4. ✅ **Network topology correct**
   - Traefik on `github_substrate-network` only
   - All services on `substrate-network` only
   - Services visible in `docker network inspect substrate-network`

5. ✅ **Traefik routing functional**
   - Dashboard accessible at `traefik.haiberdyn.local`
   - All 6 service routes registered in Traefik
   - No routing errors in Traefik logs

6. ✅ **Service accessibility**
   - Can reach all services via subdomains from browser
   - No 404 or connection refused errors
   - Traefik correctly translates subdomains to internal IPs

7. ✅ **Pipeline execution** (after manifest approved)
   - Pipeline processes ONLY approved files (excludes "excluded" files)
   - All 5 stages execute sequentially
   - No Ollama endpoint errors
   - Output files generated in `/home/ddavids/docindianabones-output/`

8. ✅ **Progress feedback functional**
   - Progress bar updates in real-time during execution
   - Stage indicators show current/complete status (not all "pending")
   - Log viewer receives and displays live logs
   - SSE events flow from pipeline to dashboard
   - No console errors, smooth real-time updates

9. ✅ **HaiberDyn Portal operational**
   - Portal accessible at `http://haiberdyn.local` and `http://portal.haiberdyn.local`
   - Shows all service cards (DIB, Traefik, n8n, Prometheus, Loki, Apprise)
   - Clicking service opens in named tab (reuses existing tabs)
   - Health indicators show green for running services

---

## Implementation Sequence

This plan assumes you'll execute phases in order:

1. **Phase 1** (1-2 hours): Compass review workflow
   - Disable auto-approve
   - Create review route and template
   - Add pause logic
   
2. **Phase 2** (1-2 hours): Progress feedback wiring
   - Add SSE event emission to pipeline
   - Add JavaScript listeners to dashboard
   - Add log streaming endpoint
   
3. **Phase 3** (1 hour): Network infrastructure (see detailed plan)
   - Fix compose files
   - Configure Traefik routes
   - Restart services
   
4. **Phase 4** (1 hour): Portal deployment
   - Create portal files
   - Add portal service to compose
   - Test access

**Total**: ~4-5 hours to complete system

---

## Testing Checklist (Per Phase)

### Phase 1 Testing
- [ ] Compass marks all files as "pending_review"
- [ ] Manifest review route accessible at `/review/manifest`
- [ ] Files shown sorted by lowest confidence
- [ ] Keep/Discard/Remaining buttons work
- [ ] Pipeline pauses and shows "paused_for_review"

### Phase 2 Testing
- [ ] Open browser DevTools Console
- [ ] Start pipeline
- [ ] Watch SSE messages arrive in console
- [ ] Progress bar updates
- [ ] Stage indicators change from pending→running→complete
- [ ] Log stream appends new lines

### Phase 3 Testing
- [ ] `docker network inspect substrate-network` shows all services
- [ ] `docker network inspect github_substrate-network` shows only traefik + dns
- [ ] `curl http://traefik.haiberdyn.local` returns response
- [ ] `curl http://dib.haiberdyn.local` returns DIB UI
- [ ] UI accessible from Windows browser at `http://dib.haiberdyn.local`

### Phase 4 Testing
- [ ] Portal accessible at `http://haiberdyn.local`
- [ ] All service cards visible
- [ ] Clicking DIB opens in new tab
- [ ] Clicking DIB again reuses existing tab
- [ ] Service health indicators show green

---

## Files Modified Summary

### Phase 1 Changes
- `src/compass.py`: Line ~240 - disable auto-approval
- `reviewer_ui/app.py`: Add `/review/manifest` and `/action/manifest/<action>` routes
- `reviewer_ui/templates/review_manifest.html`: NEW FILE
- `reviewer_ui/templates/index.html`: Add manifest review card

### Phase 2 Changes
- `src/main.py`: Add SSE event emission to all stages
- `reviewer_ui/app.py`: Add `/api/logs/stream` endpoint
- `reviewer_ui/templates/index.html`: Add JavaScript SSE listener

### Phase 3 Changes  
- `compose.yml`: Move Traefik to external network, add route labels
- `compose.infra-tools.yml`: Remove external network from services
- `compose.docindianabones.yml`: Fix network reference, add route labels

### Phase 4 Changes
- `portal/index.html`: NEW FILE
- `portal/style.css`: NEW FILE
- `portal/app.js`: NEW FILE
- `compose.yml`: Add portal service

---

## Rollback Procedure (If Needed)

```bash
# Git allows reverting individual commits
# Revert Phase 3 (most critical):
git checkout HEAD~N -- compose.yml compose.infra-tools.yml HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml
docker compose down -v
docker network prune -f
docker compose up -d

# Or full reset:
git reset --hard HEAD~N
docker system prune -a --volumes
docker compose up -d
```

---

## Known Gotchas

1. **SSE connections**: Browser tab must stay open for real-time updates. If tab is closed, SSE disconnects.
2. **Log file rotation**: Pipeline logs must write to consistent file. Watch for log rotation affecting stream.
3. **Manifest file format**: Must remain valid JSON. Ensure manifest review code doesn't corrupt structure.
4. **Docker socket access**: Traefik needs `/var/run/docker.sock` mounted and readable (check `ls -la` on socket).
5. **Port 80**: Traefik needs port 80. If system reserves it, pipeline won't start.

---

## References

- [NETWORK_ARCHITECTURE_FIX_PLAN.md](NETWORK_ARCHITECTURE_FIX_PLAN.md) - Detailed network changes
- [HAIBERDYN_PORTAL.md](../HAIBERDYN_PORTAL.md) - Portal implementation details
- [DESIGN.md](DESIGN.md) - Original system design
- [PROJECT_STATUS.md](PROJECT_STATUS.md) - Project tracking



