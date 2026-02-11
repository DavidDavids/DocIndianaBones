"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.

DocIndianaBones Review UI - Web Interface for Human Review and Pipeline Control

Flask-based web UI with:
- Configuration wizard (Setup)
- Pipeline control (Start/Stop/Pause)
- Live dashboard with SSE updates
- Human review queues (Classification, Dedup, Contradiction)

Containerized service - all data persists to WORK_PATH volume.
"""

import json
import logging
import os
import uuid
from datetime import datetime
from pathlib import Path
from functools import wraps

import yaml
import requests
from flask import (
    Flask, Blueprint, render_template, request, jsonify, 
    redirect, url_for, flash, Response, make_response
)

# Handle imports for both module and standalone execution
try:
    from .config_manager import get_config_manager, ConfigError
    from .pipeline_runner import get_pipeline_runner, PipelineStatus
    from .file_watchers import get_file_watcher, start_file_watcher
    from .events import get_sse_manager, get_event_emitter, create_sse_response
except ImportError:
    from config_manager import get_config_manager, ConfigError
    from pipeline_runner import get_pipeline_runner, PipelineStatus
    from file_watchers import get_file_watcher, start_file_watcher
    from events import get_sse_manager, get_event_emitter, create_sse_response
    
    # Version info
    try:
        from .version import VERSION, BUILD_NUMBER, BUILD_DATE
    except ImportError:
        from version import VERSION, BUILD_NUMBER, BUILD_DATE

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# =============================================================================
# Context Processors
# =============================================================================

# App Factory
# =============================================================================

app = Flask(__name__, static_folder='static')
app.secret_key = os.environ.get('SECRET_KEY', 'docindianabones-dev-key')

@app.context_processor
def inject_version():
    return dict(
        version=VERSION,
        build_number=BUILD_NUMBER, 
        build_date=BUILD_DATE
    )

# Queue file names
QUEUE_FILES = {
    "classification": "classification_queue.jsonl",
    "dedup": "dedup_queue.jsonl",
    "contradiction": "contradiction_queue.jsonl",
}


# =============================================================================
# WORK_PATH Guard - Runs before every request
# =============================================================================

@app.before_request
def check_work_path():
    """Ensure WORK_PATH is configured before processing requests."""
    # Allow static files and error page
    if request.endpoint in ('static', 'config_error'):
        return
    
    config_manager = get_config_manager()
    
    if not config_manager.is_valid:
        return render_template('error_config.html', 
                             error_message=config_manager.error_message)

@app.after_request
def add_header(response):
    """Add headers to both force latest IE rendering engine or Chrome Frame,
    and also to cache the rendered page for 10 minutes."""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    response.headers['Cache-Control'] = 'public, max-age=0'
    return response


@app.route('/config-error')
def config_error():
    """Explicit error page route."""
    config_manager = get_config_manager()
    return render_template('error_config.html',
                         error_message=config_manager.error_message)


# =============================================================================
# Context Processor - Make config_manager available in all templates
# =============================================================================

@app.context_processor
def inject_config_manager():
    """Inject config_manager into all templates."""
    return {'config_manager': get_config_manager()}


# =============================================================================
# Helper Functions
# =============================================================================

def get_work_path() -> Path:
    """Get the validated work path."""
    return get_config_manager().work_path


def get_queue_path(queue_type: str) -> Path:
    """Get path to a queue file."""
    config_manager = get_config_manager()
    return config_manager.get_queue_path(queue_type.replace('_queue.jsonl', ''))


def load_queue(queue_type: str) -> list:
    """Load a review queue from JSONL file."""
    work_path = get_work_path()
    queue_file = work_path / "queues" / QUEUE_FILES.get(queue_type, f"{queue_type}_queue.jsonl")
    
    if not queue_file.exists():
        return []
    
    items = []
    try:
        with open(queue_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    item = json.loads(line)
                    # FIX: Extract similarity from context if missing
                    if 'similarity' not in item and 'context' in item:
                        import re
                        match = re.search(r'Similarity:\s*(\d+\.?\d*)', item['context'])
                        if match:
                            item['similarity'] = float(match.group(1))
                    
                    # FIX: Extract REAL source from content (Curator consolidation obscures it)
                    # Pattern: - **Source File**: /path/to/file
                    import re
                    for i, block in enumerate(item.get("blocks", [])):
                        content = block.get("content", "")
                        # Try finding the specific metadata line typical of Curator output
                        src_match = re.search(r'\- \*\*Source File\*\*: (.+)', content)
                        if src_match:
                            clean_source = src_match.group(1).strip()
                            # If it's a win path or mnt path, try to make it readable
                            if "/mnt/c/" in clean_source:
                                clean_source = clean_source.replace("/mnt/c/", "C:/")
                            block["real_source"] = clean_source
                        else:
                            # Fallback to ## SOURCE header if available
                            header_match = re.search(r'## SOURCE: (.+)', content)
                            if header_match:
                                block["real_source"] = header_match.group(1).strip()

                    items.append(item)
    except (json.JSONDecodeError, IOError) as e:
        logger.error(f"Error loading queue {queue_type}: {e}")
        return []
    
    return items


def save_queue(queue_type: str, items: list) -> None:
    """Save items to queue JSONL file."""
    work_path = get_work_path()
    queues_dir = work_path / "queues"
    queues_dir.mkdir(parents=True, exist_ok=True)
    
    queue_file = queues_dir / QUEUE_FILES.get(queue_type, f"{queue_type}_queue.jsonl")
    
    with open(queue_file, "w", encoding="utf-8") as f:
        for item in items:
            f.write(json.dumps(item) + "\n")


def log_decision(item: dict, action: str, queue_type: str) -> None:
    """Append decision to JSONL log."""
    work_path = get_work_path()
    decisions_log = work_path / "review_decisions.jsonl"
    
    decision = {
        "timestamp": datetime.now().isoformat(),
        "queue_type": queue_type,
        "action": action,
        "item_id": item.get("id", item.get("block_id", "unknown")),
        "metadata": item,
    }
    
    with open(decisions_log, "a", encoding="utf-8") as f:
        f.write(json.dumps(decision) + "\n")


def get_queue_counts() -> dict:
    """Get count of items in each queue."""
    counts = {}
    for queue_type in QUEUE_FILES:
        items = load_queue(queue_type)
        counts[queue_type] = len(items)
    return counts


def _write_dedup_composition(item: dict, composition_text: str, work_path: Path) -> None:
    """
    Write dedup composition back to Archivist working files.
    
    Flow:
    1. Get subsystem/category from item (where source blocks are stored)
    2. Read the working file ({subsystem}_{category}.jsonl)
    3. Mark source blocks as is_merged=true (for cleanup)
    4. Append new canonical block with composition text
    5. Write updated file back to disk
    
    Args:
        item: Dedup queue item with blocks and metadata
        composition_text: User-composed canonical content
        work_path: Path to work directory
    """
    try:
        blocks = item.get("blocks", [])
        if not blocks:
            logger.warning("Dedup item has no blocks to process")
            return
        
        # Get subsystem and category from first block's metadata
        source_subsystem = item.get("subsystem", "uncategorized")
        source_category = item.get("category", "uncategorized")
        working_file = work_path / "2_archivist" / "working" / f"{source_subsystem}_{source_category}.jsonl"
        
        if not working_file.exists():
            logger.warning(f"Working file not found: {working_file}")
            return
        
        # Read all blocks from working file
        file_blocks = []
        source_block_ids = {b.get("block_id") for b in blocks}
        
        with open(working_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    block_data = json.loads(line)
                    
                    # Mark source blocks for cleanup
                    if block_data.get("block_id") in source_block_ids:
                        block_data["is_merged"] = True
                    
                    file_blocks.append(block_data)
        
        # Create canonical block from composition
        canonical_block = {
            "block_id": f"canonical_{source_subsystem}_{source_category}_{uuid.uuid4().hex[:8]}",
            "source_file": f"composed_from_{item.get('id', 'dedup')}",
            "content": composition_text,
            "size": len(composition_text.encode('utf-8')),
            "subsystem": source_subsystem,
            "category": source_category,
            "doc_type": "synthesized",
            "tags": item.get("tags", []),
            "header": f"Canonical: {source_subsystem}/{source_category}",
            "is_merged": False,
            "composed_from_blocks": list(source_block_ids),
            "timestamp": datetime.now().isoformat()
        }
        
        # Append canonical block
        file_blocks.append(canonical_block)
        
        # Write updated file back
        with open(working_file, "w", encoding="utf-8") as f:
            for block_data in file_blocks:
                f.write(json.dumps(block_data) + "\n")
        
        logger.info(
            f"✓ Written dedup composition to {working_file.name}: "
            f"{len(source_block_ids)} sources marked for cleanup, "
            f"1 canonical block added"
        )
        
    except Exception as e:
        logger.error(f"Failed to write dedup composition: {e}", exc_info=True)
        raise


# =============================================================================
# Dashboard Routes
# =============================================================================

@app.route("/")
def index():
    """Dashboard showing pipeline status and queue counts."""
    config_manager = get_config_manager()
    
    # Check if first launch (no config or empty source)
    if config_manager.is_first_launch:
        return redirect(url_for('setup_source'))
    
    config = config_manager.config
    if not config.get('source', {}).get('root_directory'):
        return redirect(url_for('setup_source'))
    
    counts = get_queue_counts()
    total = sum(counts.values())
    
    # Get pipeline status
    pipeline = get_pipeline_runner(config_manager.work_path)
    status_dict = pipeline.get_status()
    
    # Determine pipeline status using robust logic
    pipeline_status = status_dict.get('status', 'idle')
    
    # Check for pending manifest review
    work_path = config_manager.work_path
    manifest_path = work_path / "1_compass" / "manifest.json"
    manifest_pending = 0
    if manifest_path.exists():
        try:
            with open(manifest_path) as f:
                manifest_data = json.load(f)
                manifest_pending = manifest_data.get('pending_review', 0)
        except (json.JSONDecodeError, IOError):
            manifest_pending = 0

    # Status Overrides
    if pipeline_status in ['idle', 'completed']: # Completed can be resumed if checkpoint exists
        if total > 0 or manifest_pending > 0:
            pipeline_status = 'paused_for_review'
        elif status_dict.get('has_checkpoint'):
            pipeline_status = 'paused'
        
    progress_percent = status_dict.get('progress_percent', 0)
    files_processed = status_dict.get('files_processed', 0)
    files_total = status_dict.get('files_total', 0)
    current_stage = status_dict.get('current_stage', '')
    
    # Stage status (from checkpoint) - use pipeline stage names
    stages = {
        'compass': 'pending',
        'excavator': 'pending',
        'archeologist': 'pending',
        'curator': 'pending',
        'archivist': 'pending'
    }
    stage_counts = {
        'compass': '-',
        'excavator': '-',
        'archeologist': '-',
        'curator': '-',
        'archivist': '-'
    }
    
    return render_template(
        "index.html",
        counts=counts,
        queue_counts=counts,
        total=total,
        pipeline_status=pipeline_status,
        progress_percent=progress_percent,
        files_processed=files_processed,
        files_total=files_total,
        current_stage=current_stage,
        config=config,
        stages=stages,
        stage_counts=stage_counts,
        manifest_pending=manifest_pending
    )


@app.route("/preview")
def preview():
    """Preview scan - show what files would be processed."""
    config_manager = get_config_manager()
    config = config_manager.config
    
    source_dir = config.get('source', {}).get('root_directory', '')
    extensions_list = config.get('source', {}).get('extensions', [])
    exclusions = config.get('source', {}).get('exclude_directories', [])
    
    # Scan for matching files (limited preview)
    preview_files = []
    total_count = 0
    total_size = 0
    max_preview = 100
    extension_counts = {}
    
    import pathspec
    
    if source_dir and Path(source_dir).exists():
        source_path = Path(source_dir)
        
        # 1. Parse Inclusions (Extensions & Patterns)
        valid_extensions = set()
        inclusion_patterns = []
        
        for pat in extensions_list:
            pat = pat.strip()
            if not pat: continue
            if pat.startswith('.'):
                valid_extensions.add(pat.lower())
            else:
                inclusion_patterns.append(pat)
        
        inclusion_spec = pathspec.PathSpec.from_lines('gitwildmatch', inclusion_patterns)
        exclude_spec = pathspec.PathSpec.from_lines('gitwildmatch', exclusions)
        
        # Helper for optimization
        def is_parent_of_inclusion(dir_rel_path_str: str) -> bool:
             d = dir_rel_path_str.replace('\\', '/')
             if not d.endswith('/'): d += '/'
             for p in inclusion_patterns:
                 if p.replace('\\', '/').startswith(d): return True
             return False

        # Manual walk to match Compass logic exactly
        for dirpath, dirnames, filenames in os.walk(str(source_path)):
            # Calculate relative path from root
            try:
                rel_dir = Path(dirpath).relative_to(source_path)
            except ValueError:
                 continue
            
            # 1. Prune directories (Optimization)
            for i in range(len(dirnames) - 1, -1, -1):
                dirname = dirnames[i]
                d_path = rel_dir / dirname
                d_str = str(d_path) + "/"
                if d_str.startswith("./"): d_str = d_str[2:]
                
                if exclude_spec.match_file(d_str):
                     # SAFETY CHECK
                    if not is_parent_of_inclusion(d_str):
                        del dirnames[i]
            
            # 2. Filter files
            for filename in filenames:
                file_path = Path(dirpath) / filename
                rel_file = file_path.relative_to(source_path)
                rel_str = str(rel_file)
                
                is_included = False
                
                # A. Forced Inclusions
                if inclusion_patterns and inclusion_spec.match_file(rel_str):
                    is_included = True
                
                # B. Extensions
                elif file_path.suffix.lower() in valid_extensions:
                    if not exclude_spec.match_file(rel_str):
                        is_included = True

                if is_included:
                    try:
                        file_size = file_path.stat().st_size
                    except:
                        file_size = 0
                        
                    total_count += 1
                    total_size += file_size
                    ext = file_path.suffix.lower()
                    extension_counts[ext] = extension_counts.get(ext, 0) + 1
                    
                    if len(preview_files) < max_preview:
                        preview_files.append({
                            'path': str(rel_path),
                            'size': file_size
                        })
    
    # Calculate human-readable size
    if total_size > 1024 * 1024:
        total_size_human = f"{total_size / (1024*1024):.1f} MB"
    elif total_size > 1024:
        total_size_human = f"{total_size / 1024:.1f} KB"
    else:
        total_size_human = f"{total_size} bytes"
    
    # Estimate processing time (rough: 1 file per second)
    est_seconds = total_count
    if est_seconds > 3600:
        estimated_time = f"{est_seconds // 3600}h {(est_seconds % 3600) // 60}m"
    elif est_seconds > 60:
        estimated_time = f"{est_seconds // 60}m {est_seconds % 60}s"
    else:
        estimated_time = f"{est_seconds}s"
    
    page_start = 1 if preview_files else 0
    page_end = min(len(preview_files), max_preview)
    
    return render_template(
        "preview.html",
        files=preview_files,
        total_files=total_count,
        total_size_human=total_size_human,
        extension_count=len(extension_counts),
        extensions=extension_counts,
        estimated_time=estimated_time,
        page_start=page_start,
        page_end=page_end,
        max_preview=max_preview,
        config=config
    )


# =============================================================================
# Setup Wizard Routes
# =============================================================================
@app.route("/setup")
@app.route("/setup/source")
def setup_source():
    """Setup Step 1: Source directory."""
    config = get_config_manager().config
    return render_template("setup/source.html", config=config)


@app.route("/setup/source", methods=["POST"])
def setup_source_save():
    """Save source directory and proceed."""
    config_manager = get_config_manager()
    root_dir = request.form.get("root_directory", "").strip()
    
    config_manager.update_config({
        "source": {"root_directory": root_dir}
    })
    
    flash("Source directory saved.", "success")
    return redirect(url_for("setup_inclusions"))


@app.route("/setup/inclusions", methods=["GET"])
def setup_inclusions():
    """Step 2: Define inclusions (extensions and specific files)."""
    config_manager = get_config_manager()
    config = config_manager.load_config()
    return render_template("setup/inclusions.html", config=config)


@app.route("/setup/inclusions", methods=["POST"])
def setup_inclusions_save():
    """Save inclusions and proceed."""
    config_manager = get_config_manager()
    
    # Combined logic: Toggles + Custom Tags are merged in the frontend 
    # and sent as 'extensions_text' or 'extensions_list'
    # For now, assuming the UI sends a unified 'extensions_text' from the hidden area.
    
    if "extensions_text" in request.form:
        extensions = [line.strip() for line in request.form["extensions_text"].splitlines() if line.strip()]
        config_manager.update_config({
            "source": {"extensions": extensions}
        })
    
    flash("Inclusions saved.", "success")
    return redirect(url_for("setup_exclusions"))


@app.route("/setup/exclusions")
def setup_exclusions():
    """Setup Step 3: Excluded directories."""
    config = get_config_manager().config
    return render_template("setup/exclusions.html", config=config)


@app.route("/setup/exclusions", methods=["POST"])
def setup_exclusions_save():
    """Save exclusions and proceed."""
    config_manager = get_config_manager()
    # Support both list (old) and textarea (new) formats
    if "exclusions_text" in request.form:
        # Textarea format - split lines and strip whitespace
        raw_text = request.form.get("exclusions_text", "")
        exclusions = [
            line.strip() for line in raw_text.splitlines() 
            if line.strip() and not line.strip().startswith('#')
        ]
    else:
        # Fallback to old format
        exclusions = request.form.getlist("exclude_directories")
    
    # Post-process: Strip absolute paths if they match source root
    # This prevents absolute paths from breaking .gitignore logic
    current_config = config_manager.config
    source_root = current_config.get("source", {}).get("root_directory", "").replace('\\', '/')
    
    clean_exclusions = []
    for line in exclusions:
        p = line.strip().replace('\\', '/')
        if not p: continue
        
        # Robustness: Strip absolute path prefix
        if source_root and p.startswith(source_root):
             p = p[len(source_root):]
             if p.startswith('/'):
                 p = p[1:]
        
        clean_exclusions.append(p)

    config_manager.update_config({
        "source": {"exclude_directories": clean_exclusions}
    })
    
    flash("Exclusions saved.", "success")
    return redirect(url_for("setup_keywords"))





@app.route("/api/match-path", methods=["POST"])
def match_path():
    """Test a path against exclusion patterns to determine status."""
    import pathspec
    
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
        
    patterns = data.get("patterns", [])
    if isinstance(patterns, str):
        patterns = patterns.splitlines()
        
    test_path = data.get("path", "").strip()
    if not test_path:
        return jsonify({"status": "empty", "color": "gray"})
        
    # Standardize path separators
    test_path = test_path.replace('\\', '/')
        
    try:
        # 1. Check final status (Full Logic)
        full_spec = pathspec.PathSpec.from_lines('gitwildmatch', patterns)
        is_ignored = full_spec.match_file(test_path)
        
        if is_ignored:
            return jsonify({
                "status": "excluded",
                "label": "Excluded",
                "color": "red",
                "message": "Matches an exclusion pattern."
            })
            
        # 2. Check "Positive Only" status to detect Overrides (Yellow)
        # Filter for logic that WOULD exclude it if not for a negation (!)
        positive_patterns = [p for p in patterns if p.strip() and not p.strip().startswith('!')]
        positive_spec = pathspec.PathSpec.from_lines('gitwildmatch', positive_patterns)
        would_be_ignored = positive_spec.match_file(test_path)
        
        if would_be_ignored:
            # It IS NOT ignored (final), but WOULD BE (positive only)
            # This means a negation rule saved it.
            return jsonify({
                "status": "included_override",
                "label": "Included (Override)",
                "color": "yellow",
                "message": "Included via '!' override rule."
            })
            
        # 3. Standard Include (Green)
        return jsonify({
            "status": "included",
            "label": "Included",
            "color": "green",
            "message": "Standard file inclusion."
        })
        
    except Exception as e:
        logger.error(f"Error matching path: {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/setup/keywords")
def setup_keywords():
    """Setup Step 4: Keywords."""
    config = get_config_manager().config
    return render_template("setup/keywords.html", config=config)


@app.route("/setup/keywords", methods=["POST"])
def setup_keywords_save():
    """Save keywords and proceed."""
    config_manager = get_config_manager()
    keywords = request.form.getlist("keywords")
    
    config_manager.update_config({"keywords": keywords})
    
    flash("Keywords saved.", "success")
    return redirect(url_for("setup_thresholds"))


@app.route("/setup/thresholds")
def setup_thresholds():
    """Setup Step 5: Thresholds."""
    config = get_config_manager().config
    return render_template("setup/thresholds.html", config=config)


@app.route("/setup/thresholds", methods=["POST"])
def setup_thresholds_save():
    """Save thresholds and proceed."""
    config_manager = get_config_manager()
    
    thresholds = {
        "auto_approve": float(request.form.get("auto_approve", 0.50)),
        "relevance_minimum": float(request.form.get("relevance_minimum", 0.30)),
        "dedup_review": float(request.form.get("dedup_review", 0.72)),
        "dedup_auto_merge": float(request.form.get("dedup_auto_merge", 0.82)),
    }
    
    config_manager.update_config({"thresholds": thresholds})
    
    flash("Thresholds saved.", "success")
    return redirect(url_for("setup_ollama"))


@app.route("/setup/ollama")
def setup_ollama():
    """Setup Step 6: Ollama connection."""
    config = get_config_manager().config
    return render_template("setup/ollama.html", config=config)


@app.route("/setup/ollama", methods=["POST"])
def setup_ollama_save():
    """Save Ollama settings and proceed."""
    config_manager = get_config_manager()
    
    ollama = {
        "llm_host": request.form.get("llm_host", "http://localhost:11434"),
        "llm_model": request.form.get("llm_model", "qwen2.5:7b"),
        "embed_host": request.form.get("embed_host", "http://localhost:11434"),
        "embed_model": request.form.get("embed_model", "nomic-embed-text"),
        "timeout": int(request.form.get("timeout", 120)),
    }
    
    config_manager.update_config({"ollama": ollama})
    
    flash("Ollama settings saved.", "success")
    return redirect(url_for("setup_output"))


@app.route("/setup/output")
def setup_output():
    """Setup Step 7: Output settings."""
    config_manager = get_config_manager()
    config = config_manager.config
    return render_template(
        "setup/output.html", 
        config=config,
        work_path=str(config_manager.work_path)
    )


@app.route("/setup/output", methods=["POST"])
def setup_output_save():
    """Save output/performance settings and proceed."""
    config_manager = get_config_manager()
    
    performance = {
        "scan_bytes": int(request.form.get("scan_bytes", 51200)),
        "block_size": int(request.form.get("block_size", 20480)),
        "throttle_delay": float(request.form.get("throttle_delay", 0.1)),
        "streaming": True,
    }
    
    config_manager.update_config({"performance": performance})
    
    flash("Output settings saved.", "success")
    return redirect(url_for("setup_review"))


@app.route("/setup/review")
def setup_review():
    """Setup Step 8: Review configuration."""
    config_manager = get_config_manager()
    config = config_manager.config
    
    # Generate YAML preview
    config_yaml = yaml.dump(config, default_flow_style=False, sort_keys=False)
    
    return render_template(
        "setup/review.html",
        config=config,
        config_yaml=config_yaml,
        work_path=str(config_manager.work_path)
    )


# =============================================================================
# Pipeline Control Routes
# =============================================================================

@app.route("/pipeline/start", methods=["POST"])
def pipeline_start():
    """Start the pipeline."""
    config_manager = get_config_manager()
    pipeline = get_pipeline_runner(config_manager.work_path)
    
    # Add SSE listener for real-time progress updates
    def emit_stage_progress(state_dict: dict) -> None:
        """Emit stage progress via SSE when pipeline state changes."""
        try:
            get_event_emitter().emit('stage_progress', {
                'status': state_dict.get('status'),
                'current_stage': state_dict.get('current_stage'),
                'files_processed': state_dict.get('files_processed'),
                'files_total': state_dict.get('files_total'),
                'progress_percent': state_dict.get('progress_percent'),
                'error_message': state_dict.get('error_message')
            })
        except Exception as e:
            logger.error(f"Error emitting stage progress: {e}")
    
    pipeline.add_listener(emit_stage_progress)
    
    config_path = config_manager.config_file
    resume = request.form.get("resume", "false").lower() == "true"
    force_clean = request.form.get("force_clean", "false").lower() == "true"
    
    success = pipeline.start(config_path, resume=resume, force_clean=force_clean)
    
    if request.headers.get('Accept') == 'application/json':
        return jsonify({"success": success, "status": pipeline.get_status()})
    
    if success:
        flash("Pipeline started.", "success")
    else:
        flash("Failed to start pipeline.", "error")
    
    return redirect(url_for("index"))



@app.route("/pipeline/stop", methods=["POST"])
def pipeline_stop():
    """Stop the pipeline gracefully."""
    config_manager = get_config_manager()
    pipeline = get_pipeline_runner(config_manager.work_path)
    
    graceful = request.form.get("graceful", "true").lower() == "true"
    success = pipeline.stop(graceful=graceful)
    
    if request.headers.get('Accept') == 'application/json':
        return jsonify({"success": success, "status": pipeline.get_status()})
    
    flash("Pipeline stop requested." if success else "Pipeline not running.", "info")
    return redirect(url_for("index"))


@app.route("/pipeline/pause", methods=["POST"])
def pipeline_pause():
    """Pause the pipeline at next checkpoint."""
    config_manager = get_config_manager()
    pipeline = get_pipeline_runner(config_manager.work_path)
    
    success = pipeline.pause()
    
    if request.headers.get('Accept') == 'application/json':
        return jsonify({"success": success, "status": pipeline.get_status()})
    
    flash("Pipeline pause requested." if success else "Pipeline not running.", "info")
    return redirect(url_for("index"))


@app.route("/pipeline/resume", methods=["POST"])
def pipeline_resume():
    """Resume the pipeline from checkpoint, blocking if reviews are pending."""
    config_manager = get_config_manager()
    pipeline = get_pipeline_runner(config_manager.work_path)
    
    # Check for pending reviews before allowing resume
    counts = get_queue_counts()
    if sum(counts.values()) > 0:
        flash("⚠️ Cannot resume pipeline: Items pending in review queues.", "warning")
        return redirect(url_for("index"))
    
    # NEW: Check if manifest review is still pending
    manifest_path = config_manager.work_path / "1_compass" / "manifest.json"
    if manifest_path.exists():
        try:
            with open(manifest_path) as f:
                manifest_data = json.load(f)
                if manifest_data.get('pending_review', 0) > 0:
                    flash("⚠️ Cannot resume pipeline: Manifest review pending.", "warning")
                    return redirect(url_for('review_manifest'))
        except (json.JSONDecodeError, IOError):
            pass

    success = pipeline.resume()
    
    if request.headers.get('Accept') == 'application/json':
        return jsonify({"success": success, "status": pipeline.get_status()})
    
    if success:
        flash("Pipeline resumed.", "success")
    else:
        # If it failed to resume, maybe it just needs a start?
        # But pipeline.resume() is generally what we want for state recovery.
        flash("Could not resume pipeline. It may already be running or no checkpoint exists.", "error")
    
    return redirect(url_for("index"))


@app.route("/api/logs")
def get_logs():
    """Get last N lines of pipeline log file."""
    config_manager = get_config_manager()
    # Try both locations where pipeline.log might be written
    log_path = config_manager.work_path / "pipeline.log"
    if not log_path.exists():
        log_path = config_manager.work_path / "logs" / "pipeline.log"
    
    lines = request.args.get('lines', default=100, type=int)
    
    if not log_path.exists():
        return jsonify({"logs": [], "exists": False})
    
    try:
        with open(log_path, 'r') as f:
            all_lines = f.readlines()
        
        # Get last N lines
        tail_lines = all_lines[-lines:] if len(all_lines) > lines else all_lines
        
        return jsonify({
            "logs": [line.rstrip('\n') for line in tail_lines],
            "exists": True,
            "total_lines": len(all_lines)
        })
    except Exception as e:
        logger.error(f"Error reading logs: {e}")
        return jsonify({"logs": [f"Error reading logs: {e}"], "exists": True, "error": True}), 500


@app.route("/pipeline/status")
def pipeline_status():
    """Get pipeline status as JSON."""
    config_manager = get_config_manager()
    pipeline = get_pipeline_runner(config_manager.work_path)
    status_info = pipeline.get_status()
    
    # Robust status resolution (Matches index logic)
    status = status_info.get('status', 'idle')
    
    # Count review items for pause detection
    counts = get_queue_counts()
    total = sum(counts.values())
    
    # Check manifest
    work_path = config_manager.work_path
    manifest_path = work_path / "1_compass" / "manifest.json"
    manifest_pending = 0
    if manifest_path.exists():
        try:
            with open(manifest_path) as f:
                manifest_data = json.load(f)
                manifest_pending = manifest_data.get('pending_review', 0)
        except:
            pass

    if status in ['idle', 'completed']:
        if total > 0 or manifest_pending > 0:
            status = 'paused_for_review'
        elif status_info.get('has_checkpoint'):
            status = 'paused'
    
    status_info['status'] = status
    
    # Add process health check
    if status_info['status'] == 'running':
        if pipeline.process:
            poll_result = pipeline.process.poll()
            status_info['process_alive'] = poll_result is None
            status_info['process_pid'] = pipeline.process.pid if poll_result is None else None
        else:
            status_info['process_alive'] = False
            status_info['process_pid'] = None
    
    return jsonify(status_info)


# =============================================================================
# Manifest Review Routes (Human-in-the-Loop Compass Workflow)
# =============================================================================

@app.route("/review/manifest")
def review_manifest():
    """Show Compass manifest files for human review (one at a time, lowest confidence first).
    
    BLOCKING CONFIGURATION STEP: Manifest review pauses Compass stage and requires 
    user decisions before the pipeline can proceed to Excavator.
    
    Flow:
    - Load manifest from 1_compass/manifest.json
    - Filter to pending_review files, sort by confidence (lowest = most uncertain first)
    - Display one file at a time with Keep/Discard buttons
    - Auto-advance after each decision to next pending file
    - When all files reviewed (pending_review == 0), show completion summary
    """
    config_manager = get_config_manager()
    work_path = config_manager.work_path
    
    # Load manifest
    manifest_path = work_path / "1_compass" / "manifest.json"
    if not manifest_path.exists():
        flash("❌ No manifest found. Run Compass stage first.", "error")
        return redirect(url_for('index'))
    
    try:
        with open(manifest_path) as f:
            manifest_data = json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        logger.error(f"Error loading manifest: {e}")
        flash(f"❌ Error loading manifest: {e}", "error")
        return redirect(url_for('index'))
    
    # Filter pending files, sort by confidence (lowest first) + path (for stability)
    import pathspec
    
    # helper to check if path matches filters
    filters = manifest_data.get("review_filters", [])
    source_root = manifest_data.get('source_root', '').replace('\\', '/')
    spec = None
    if filters:
        norm_filters = []
        for pat in filters:
            p = pat.replace('\\', '/')
            # Robustness: If pattern is absolute and matches source_root, make it relative
            if source_root and p.startswith(source_root):
                p = p[len(source_root):]
                if p.startswith('/'):
                    p = p[1:]
            norm_filters.append(p)
        if norm_filters:
            spec = pathspec.PathSpec.from_lines('gitwildmatch', norm_filters)

    all_pending = [f for f in manifest_data.get('files', []) if f.get('status') == 'pending_review']
    
    # Separate visible vs filtered
    visible_pending = []
    filtered_count = 0
    
    for f in all_pending:
        is_filtered = False
        if spec:
            rel_path = f['path'].replace('\\', '/')
            check_path = rel_path
            if source_root and check_path.startswith(source_root):
                 check_path = check_path[len(source_root):]
                 if check_path.startswith('/'):
                     check_path = check_path[1:]
            
            if spec.match_file(check_path):
                is_filtered = True
        
        if is_filtered:
            filtered_count += 1
        else:
            visible_pending.append(f)
            
    pending_files = visible_pending
    
    # Secondary sort by path ensures stable order if confidence scores are identical
    pending_files.sort(key=lambda x: (x.get('confidence_score', 1.0), x.get('path', '')))
    
    # If all files reviewed, show completion summary
    if not pending_files and filtered_count == 0:
        if manifest_data.get('pending_review', 0) == 0:
            # All files reviewed - show completion summary
            return render_template(
                'review_manifest.html',
                manifest_data=manifest_data,
                show_completion_summary=True,
                summary_message=f"✅ Review complete! {manifest_data.get('approved_files', 0)} files approved, {manifest_data.get('excluded_files', 0)} excluded.",
                can_begin_process=manifest_data.get('approved_files', 0) > 0
            )
        else:
            # Shouldn't happen (inconsistency in manifest)
            logger.warning("INCONSISTENCY: pending_review count doesn't match actual pending files")
            flash("⚠️ Manifest inconsistency detected. Please restart the review.", "warning")
            return redirect(url_for('index'))
    
    # Handle case where ONLY filtered files remain -> Show completion summary!
    # User can then "Begin Process" to auto-exclude them.
    if not pending_files and filtered_count > 0:
         return render_template(
                'review_manifest.html',
                manifest_data=manifest_data,
                show_completion_summary=True,
                summary_message=f"✅ Review complete! {manifest_data.get('approved_files', 0)} files approved. {filtered_count} files are filtered and will be excluded.",
                can_begin_process=True
            )
    
    # Get first pending file (lowest confidence)
    current_file = pending_files[0]
    
    # Load file content for display
    file_path = Path(current_file['path'])
    try:
        content = file_path.read_text(encoding='utf-8', errors='replace')
        # Limit display to first 5000 chars to avoid overwhelming the UI
        # Limit display to first 5000 chars to avoid overwhelming the UI
        if len(content) > 5000:
            content = content[:5000] + "\n... (content truncated for display)"
    except Exception as e:
        content = f"❌ Error loading file: {e}"
        logger.warning(f"Could not read {file_path}: {e}")
    
    response = make_response(render_template(
        'review_manifest.html',
        manifest_data=manifest_data,
        current_file=current_file,
        content=content,
        pending_count=len(pending_files),
        filtered_count=filtered_count
    ))
    # Prevent caching of the review page to ensure count updates show immediately
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


@app.route("/action/manifest/<action>", methods=['POST'])
def manifest_action(action):
    """Handle manifest review actions: keep, discard, remaining, cancel.
    
    BLOCKING CONFIGURATION STEP: Manifest review pauses Compass and requires user decisions
    before pipeline can proceed to Excavator. No file locking needed (serial by architecture).
    
    Flow:
    - Load manifest from 1_compass/manifest.json
    - Apply decision (Keep/Discard) to current file
    - Save manifest after every decision (preserves user work)
    - Auto-advance to next pending file, OR show completion summary if all reviewed
    - When pending_review == 0, manifest is ready for "Begin Process" button
    """
    config_manager = get_config_manager()
    work_path = config_manager.work_path
    manifest_path = work_path / "1_compass" / "manifest.json"
    
    # Load current manifest state
    try:
        with open(manifest_path) as f:
            manifest_data = json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        logger.error(f"Error loading manifest: {e}")
        flash(f"❌ Error loading manifest: {e}", "error")
        return redirect(url_for('review_manifest'))
    
    file_path = request.form.get('file_path')
    
    # Helper to normalize paths for comparison (handle Windows/Linux slashes)
    def normalize_path(p):
        return str(p).replace('\\', '/').strip()

    target_path = normalize_path(file_path)
    
    # Apply decision to the given file
    matched = False
    if action == 'keep':
        # Mark this file as approved
        for f in manifest_data['files']:
            if normalize_path(f['path']) == target_path:
                if f['status'] == 'pending_review':  # Only process if still pending
                    f['status'] = 'approved'
                    manifest_data['approved_files'] += 1
                    manifest_data['pending_review'] -= 1
                    matched = True
                break
    
    elif action == 'discard':
        # Mark this file as excluded
        for f in manifest_data['files']:
            if normalize_path(f['path']) == target_path:
                if f['status'] == 'pending_review':  # Only process if still pending
                    f['status'] = 'excluded'
                    manifest_data['excluded_files'] += 1
                    manifest_data['pending_review'] -= 1
                    matched = True
                break
    
    elif action == 'remaining':
        # Approve ALL remaining visible (non-filtered) files
        import pathspec
        
        # 1. Get current filters
        filters = manifest_data.get("review_filters", [])
        source_root = manifest_data.get('source_root', '').replace('\\', '/')
        
        # Create spec if filters exist
        spec = None
        if filters:
            # Normalize filters just in case
            norm_filters = []
            for pat in filters:
                p = pat.replace('\\', '/')
                # Robustness: Strip source root if absolute
                if source_root and p.startswith(source_root):
                    p = p[len(source_root):]
                    if p.startswith('/'):
                        p = p[1:]
                norm_filters.append(p)
            
            if norm_filters:
                spec = pathspec.PathSpec.from_lines('gitwildmatch', norm_filters)
        
        approved_count_batch = 0
        
        for f in manifest_data['files']:
            if f['status'] == 'pending_review':
                # Check if filtered
                is_filtered = False
                if spec:
                    rel_path = f['path'].replace('\\', '/')
                    # Check relative to source root
                    check_path = rel_path
                    if source_root and check_path.startswith(source_root):
                         if len(check_path) > len(source_root) and check_path[len(source_root)] == '/':
                             check_path = check_path[len(source_root)+1:]
                
                    if spec.match_file(check_path):
                        is_filtered = True
                
                # ONLY approve if NOT filtered (visible)
                if not is_filtered:
                    f['status'] = 'approved'
                    manifest_data['approved_files'] += 1
                    manifest_data['pending_review'] -= 1
                    approved_count_batch += 1
                    
        matched = True
        logger.info(f"Batch approved {approved_count_batch} visible files. Filtered files left pending.")
    
    elif action == 'cancel':
        flash("Review cancelled. Manifest unchanged.", "warning")
        return redirect(url_for('index'))
    
    else:
        flash(f"❌ Unknown action: {action}", "error")
        return redirect(url_for('review_manifest'))
    
    if not matched and action in ['keep', 'discard']:
        logger.warning(f"Could not find file to update: {file_path}")
        # Don't fail hard, just redirect - might have been processed by another request
    
    # CRITICAL: Save manifest after EVERY decision
    # Preserves user work if browser closes mid-review
    try:
        with open(manifest_path, 'w') as f:
            json.dump(manifest_data, f, indent=2)
        logger.info(f"Manifest decision saved: {action} on {file_path} ({manifest_data['pending_review']} pending)")
    except (OSError, IOError) as e:
        logger.error(f"CRITICAL: Failed to save manifest after {action} decision: {e}")
        flash(f"❌ Error saving decision: {e}. Check disk space and file permissions.", "error")
        return redirect(url_for('review_manifest'))
    
    # Emit SSE event for live UI update (real-time count)
    try:
        emitter = get_event_emitter()
        if emitter:
            emitter.emit('manifest_review', {
                'action': action,
                'file': file_path,
                'remaining': manifest_data['pending_review']
            })
        else:
            logger.warning("Could not get event emitter for manifest_review")
    except Exception as e:
        logger.error(f"Error emitting manifest_review event: {e}")
    
    # Update stage progress card
    try:
        emitter = get_event_emitter()
        if emitter:
            emitter.emit('stage_progress', {
                'stage': 'compass',
                'status': 'paused_for_review' if manifest_data['pending_review'] > 0 else 'review_complete',
                'count': manifest_data['pending_review']
            })
        else:
            logger.warning("Could not get event emitter for stage_progress")
    except Exception as e:
        logger.error(f"Error emitting stage_progress event: {e}")
    
    # AUTO-ADVANCE: Get next pending file to review
    next_pending = None
    for f in manifest_data['files']:
        if f['status'] == 'pending_review':
            next_pending = f
            break
    
    # If all files reviewed, show completion summary (not redirect)
    if manifest_data['pending_review'] == 0:
        # VALIDATION: Check if user excluded ALL files
        if manifest_data['approved_files'] == 0:
            logger.warning("CRITICAL: Review complete but ZERO files approved - cannot proceed")
            flash(
                "⚠️ Warning: No files approved. Pipeline cannot proceed without at least one approved file. "
                "Please review again and approve files, or cancel.",
                "warning"
            )
            # Return review_manifest with completion summary + option to go back and fix
            return render_template(
                'review_manifest.html',
                manifest_data=manifest_data,
                show_completion_summary=True,
                summary_message='❌ Review complete but no files approved. Pipeline cannot proceed.'
            )
        
        # SUCCESS: Valid review completion (at least one file approved)
        logger.info(f"Manifest review COMPLETE: {manifest_data['approved_files']} approved, {manifest_data['excluded_files']} excluded")
        
        # Show completion summary with "Begin Process" button
        return render_template(
            'review_manifest.html',
            manifest_data=manifest_data,
            show_completion_summary=True,
            summary_message=f"✅ Review complete! {manifest_data['approved_files']} files approved, {manifest_data['excluded_files']} excluded. Ready to proceed.",
            can_begin_process=True
        )
    
    # NOT YET COMPLETE: Auto-advance to next pending file
    # We Redirect to ensure URL is clean and browser history works
    return redirect(url_for('review_manifest'))


@app.route("/action/manifest/begin_process", methods=['POST'])
def begin_manifest_process():
    """Lock manifest and start Excavator phase.
    
    BLOCKING POINT: Once user clicks "Begin Process", manifest is locked (no more edits).
    This immediately initiates the Excavator phase with the approved file list.
    
    Key invariant: pending_review MUST be 0 and approved_files > 0 before reaching here.
    """
    config_manager = get_config_manager()
    work_path = config_manager.work_path
    manifest_path = work_path / "1_compass" / "manifest.json"
    
    # Load current manifest and validate it's ready for processing
    try:
        with open(manifest_path) as f:
            manifest_data = json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        logger.error(f"Error loading manifest for begin_process: {e}")
        flash(f"❌ Error loading manifest: {e}", "error")
        return redirect(url_for('review_manifest'))
    
    # Validation: Cannot proceed without all files reviewed
    # Validation: Check for pending files
    # Logic Update: If files are pending, it means they were FILTERED (Hidden).
    # We now AUTO-EXCLUDE them as "Discarded".
    if manifest_data['pending_review'] > 0:
        logger.info(f"Finalizing: Found {manifest_data['pending_review']} pending (filtered) files. Auto-excluding them.")
        
        excluded_count_batch = 0
        for f in manifest_data['files']:
            if f['status'] == 'pending_review':
                f['status'] = 'excluded'
                manifest_data['excluded_files'] += 1
                manifest_data['pending_review'] -= 1
                excluded_count_batch += 1
        
        # Save the updated status before locking
        with open(manifest_path, 'w') as f:
            json.dump(manifest_data, f, indent=2)
            
        flash(f"Finalized: {excluded_count_batch} filtered files were discarded.", "info")
    
    # Validation: Cannot proceed with zero approved files
    if manifest_data['approved_files'] == 0:
        flash("⚠️ Cannot begin processing: No files approved. Please review and approve files.", "warning")
        return redirect(url_for('review_manifest'))
    
    # Mark manifest as locked (locked=True added to top-level JSON)
    # This prevents any further edits through the UI
    manifest_data['locked'] = True
    manifest_data['locked_at'] = datetime.utcnow().isoformat()
    
    # CRITICAL TRANSFORMATION: Rewrite manifest to contain ONLY approved files
    # Excavator.extract_all() will read this authoritative file
    # Excluded files are PERMANENTLY removed from the manifest
    approved_only = {
        'timestamp': manifest_data['timestamp'],
        'source_root': manifest_data['source_root'],
        'keywords_used': manifest_data['keywords_used'],
        'total_files': manifest_data['approved_files'],
        'approved_files': manifest_data['approved_files'],
        'excluded_files': manifest_data['excluded_files'],
        'pending_review': 0,
        'locked': True,
        'locked_at': datetime.utcnow().isoformat(),
        'files': [f for f in manifest_data['files'] if f['status'] == 'approved']  # ONLY approved files
    }
    
    # Write the finalized manifest
    try:
        with open(manifest_path, 'w') as f:
            json.dump(approved_only, f, indent=2)
        logger.info(f"✓ Manifest finalized and locked: {manifest_data['approved_files']} approved, {manifest_data['excluded_files']} excluded")

        # CRITICAL FIX: Write pipeline checkpoint so --resume works
        # The pipeline runner expects this file to know "compass" is done.
        checkpoint_path = work_path / "pipeline_checkpoint.json"
        with open(checkpoint_path, 'w') as f:
            json.dump({
                "last_completed_stage": "compass",
                "timestamp": datetime.utcnow().isoformat()
            }, f, indent=2)
        logger.info("✓ Wrote pipeline_checkpoint.json to force resume at Excavator")
    except (OSError, IOError) as e:
        logger.error(f"CRITICAL: Failed to write finalized manifest: {e}")
        flash(f"❌ Error saving manifest: {e}. Check disk space and permissions.", "error")
        return redirect(url_for('review_manifest'))
    
    # Emit SSE event that manifest review is complete
    get_event_emitter().emit('manifest_review_complete', {
        'approved_files': manifest_data['approved_files'],
        'excluded_files': manifest_data['excluded_files'],
        'message': 'Manifest locked. Starting Excavator phase...'
    })
    
    # Start Excavator phase via pipeline runner
    # This is the actual resumption of the pipeline after manifest review
    try:
        pipeline_runner = get_pipeline_runner(config_manager.work_path)
        
        # Add SSE listener for real-time progress updates during Excavator start
        def emit_excavator_progress(state_dict: dict) -> None:
            """Emit stage progress via SSE when pipeline state changes."""
            try:
                get_event_emitter().emit('stage_progress', {
                    'status': state_dict.get('status'),
                    'current_stage': state_dict.get('current_stage'),
                    'files_processed': state_dict.get('files_processed'),
                    'files_total': state_dict.get('files_total'),
                    'progress_percent': state_dict.get('progress_percent'),
                    'error_message': state_dict.get('error_message')
                })
            except Exception as e:
                logger.error(f"Error emitting stage progress: {e}")
        
        pipeline_runner.add_listener(emit_excavator_progress)
        
        # Start from Excavator stage EXPLICITLY (Bypassing insecure Checkpoint/Resume logic)
        config_path = config_manager.config_file
        success = pipeline_runner.start(config_path, resume=False, start_stage="excavator")
        
        if success:
            logger.info("✓ Excavator phase started successfully")
        else:
            logger.error("Failed to start Excavator phase")
            flash("❌ Failed to start Excavator phase. Check logs for details.", "error")
            return redirect(url_for('index'))
            
    except Exception as e:
        logger.error(f"Error starting Excavator phase: {e}")
        flash(f"❌ Error starting Excavator phase: {e}", "error")
        return redirect(url_for('index'))
    
    # Redirect to dashboard to show real-time progress
    return redirect(url_for('index'))



# =============================================================================
# Review Queue Routes
# =============================================================================

@app.route("/queue/<queue_type>")
def queue_list(queue_type: str):
    """List all items in a queue."""
    if queue_type not in QUEUE_FILES:
        return "Invalid queue type", 404
    
    items = load_queue(queue_type)
    return render_template(
        "queue_list.html",
        queue_type=queue_type,
        items=items,
        count=len(items)
    )


@app.route("/review/<queue_type>/<int:index>")
def review_item(queue_type: str, index: int):
    """Review a single item with full content display."""
    if queue_type not in QUEUE_FILES:
        return "Invalid queue type", 404
    
    items = load_queue(queue_type)
    
    if index < 0 or index >= len(items):
        return redirect(url_for("queue_list", queue_type=queue_type))
    
    item = items[index]
    
    # Determine template based on queue type
    templates = {
        "dedup": "review_dedup.html",
        "contradiction": "review_contradiction.html",
        "classification": "review_classification.html"
    }
    template = templates.get(queue_type, "review_classification.html")
    
    return render_template(
        template,
        queue_type=queue_type,
        item=item,
        index=index,
        total=len(items),
        has_next=index + 1 < len(items),
        has_prev=index > 0
    )


@app.route("/action/<queue_type>/<int:index>", methods=["POST"])
def perform_action(queue_type: str, index: int):
    """Process a review action."""
    if queue_type not in QUEUE_FILES:
        return jsonify({"error": "Invalid queue type"}), 404
    
    action = request.form.get("action", "").lower()
    action = request.form.get("action", "").lower()
    valid_actions = ["keep", "discard", "merge", "skip", "keep_left", "keep_right"]
    
    if action not in valid_actions:
        return jsonify({"error": f"Invalid action: {action}"}), 400
    
    items = load_queue(queue_type)
    
    if index < 0 or index >= len(items):
        return jsonify({"error": "Invalid index"}), 404
    
    item = items[index]
    
    if action == "skip":
        next_index = index + 1 if index + 1 < len(items) else 0
        return redirect(url_for("review_item", queue_type=queue_type, index=next_index))
    
    # Log the decision
    log_decision(item, action, queue_type)
    
    # Remove item from queue
    items.pop(index)
    save_queue(queue_type, items)
    
    # Emit queue update event
    event_emitter = get_event_emitter()
    event_emitter.emit_queue_update(get_queue_counts())
    
    # Navigate to next item or back to list
    if items:
        next_index = min(index, len(items) - 1)
        return redirect(url_for("review_item", queue_type=queue_type, index=next_index))
    else:
        return redirect(url_for("queue_list", queue_type=queue_type))


@app.route("/bulk/<queue_type>", methods=["POST"])
def bulk_action(queue_type: str):
    """Process bulk action on remaining items."""
    if queue_type not in QUEUE_FILES:
        return jsonify({"error": "Invalid queue type"}), 404
    
    action = request.form.get("action", "").lower()
    
    if action not in ["keep_all", "discard_all"]:
        return jsonify({"error": f"Invalid bulk action: {action}"}), 400
    
    items = load_queue(queue_type)
    base_action = "keep" if action == "keep_all" else "discard"
    
    for item in items:
        log_decision(item, base_action, queue_type)
    
    save_queue(queue_type, [])
    
    # Emit queue update event
    event_emitter = get_event_emitter()
    event_emitter.emit_queue_update(get_queue_counts())
    
    return redirect(url_for("index"))


# =============================================================================
# Dedup Composition Route (Advanced Multi-Source Selection)
# =============================================================================

@app.route("/compose/dedup/<int:index>", methods=["GET", "POST"])
def dedup_compose(index: int):
    """
    Advanced dedup composition interface.
    
    User selects pieces from multiple source chunks to compose a single
    canonical result, with LLM assistance for composition guidance.
    
    Per PROJECT_STATUS.md Archivist Architecture:
    - Shows all chunks in dedup group
    - User selects pieces from each
    - LLM assists with composition suggestions
    - Preview shows composed result
    - Approval writes composition back to working files
    - Sources marked for cleanup
    """
    items = load_queue("dedup")
    
    if index < 0 or index >= len(items):
        flash("❌ Invalid dedup item index", "error")
        return redirect(url_for("queue_list", queue_type="dedup"))
    
    item = items[index]
    
    if request.method == "GET":
        # Display composition interface with source chunks
        blocks = item.get("blocks", [])
        
        return render_template(
            "review_dedup_compose.html",
            index=index,
            total=len(items),
            item=item,
            blocks=blocks,
            block_count=len(blocks)
        )
    
    elif request.method == "POST":
        # User submitted composition
        action = request.form.get("action", "").lower()
        
        if action == "compose":
            # User is requesting LLM composition guidance
            selected_indices = request.form.getlist("selected_blocks[]")
            blocks = item.get("blocks", [])
            
            if not selected_indices:
                return jsonify({"error": "No blocks selected"}), 400
            
            # Call LLM for composition guidance
            selected_blocks = [blocks[int(i)] for i in selected_indices if i.isdigit()]
            guidance = _get_llm_composition_guidance(selected_blocks)
            
            return jsonify({
                "success": True,
                "guidance": guidance,
                "selected_count": len(selected_blocks)
            })
        
        elif action == "approve":
            # User approved composition - write canonical chunk to working file
            composition_text = request.form.get("composition", "").strip()
            
            if not composition_text:
                return jsonify({"error": "Composition cannot be empty"}), 400
            
            # Write composition result back to Archivist working files
            try:
                _write_dedup_composition(item, composition_text, get_config_manager().work_path)
            except Exception as e:
                logger.error(f"Failed to write composition to working files: {e}")
                flash(f"⚠️ Composition saved but failed to update working files: {e}", "warning")
            
            # Log decision
            log_decision(item, "composed", "dedup")
            
            # Remove from queue
            items.pop(index)
            save_queue("dedup", items)
            
            # Emit queue update
            event_emitter = get_event_emitter()
            event_emitter.emit_queue_update(get_queue_counts())
            
            flash("✓ Dedup composition approved and saved", "success")
            
            # Navigate to next dedup item or back to queue
            if items:
                next_index = min(index, len(items) - 1)
                return redirect(url_for("dedup_compose", index=next_index))
            else:
                return redirect(url_for("queue_list", queue_type="dedup"))
        
        else:
            return jsonify({"error": f"Invalid action: {action}"}), 400


def _get_llm_composition_guidance(blocks: list) -> str:
    """
    Get LLM guidance on composing multiple blocks.
    
    Args:
        blocks: List of Block dicts to compose
        
    Returns:
        LLM suggestion for composition
    """
    try:
        # Format blocks for LLM
        block_texts = []
        for i, block in enumerate(blocks):
            content = block.get("content", "")[:500]  # Limit to 500 chars per block
            block_texts.append(f"Block {i+1}:\n{content}")
        
        prompt = f"""You are helping compose a canonical chunk from multiple similar sources.

These {len(blocks)} blocks are semantically similar and will be merged into one:

{chr(10).join(block_texts)}

Suggest a composition strategy that:
1. Preserves all unique facts and information
2. Removes redundant sentences/phrasing
3. Organizes information logically (general → specific)
4. Maintains source attribution for each fact

Provide a brief suggestion for composition (2-3 sentences):"""

        # Call OllamaClient for LLM guidance
        from ollama_client import OllamaClient
        ollama = OllamaClient()
        response = ollama.generate(prompt, max_tokens=300)
        
        return response.get("response", "Unable to generate guidance")
    
    except Exception as e:
        logger.warning(f"Failed to get LLM composition guidance: {e}")
        return "Unable to generate LLM guidance. Please compose manually."


# =============================================================================
# API Routes
# =============================================================================

@app.route("/api/stats")
def api_stats():
    """API endpoint for queue statistics."""
    config_manager = get_config_manager()
    counts = get_queue_counts()
    
    return jsonify({
        "queues": counts,
        "total": sum(counts.values()),
        "work_path": str(config_manager.work_path) if config_manager.is_valid else None
    })


@app.route("/api/config")
def api_config():
    """API endpoint to get current config."""
    config_manager = get_config_manager()
    return jsonify(config_manager.config)


@app.route("/api/bulk-exclude-preview", methods=["POST"])
def bulk_exclude_preview():
    """Preview how many pending files would be excluded by a pattern."""
    import pathspec
    
    data = request.json
    pattern = data.get("pattern", "").strip()
    if not pattern:
        return jsonify({"count": 0})
        
    try:
        config_manager = get_config_manager()
        work_path = config_manager.work_path
        manifest_path = work_path / "1_compass" / "manifest.json"
        
        if not manifest_path.exists():
             return jsonify({"count": 0})
             
        with open(manifest_path) as f:
            manifest_data = json.load(f)
            
        source_root = manifest_data.get('source_root', '').replace('\\', '/')
        
        normalized_pattern = pattern.replace('\\', '/')
        # Robustness: Strip absolute path prefix if it matches source root
        if source_root and normalized_pattern.startswith(source_root):
            normalized_pattern = normalized_pattern[len(source_root):]
            if normalized_pattern.startswith('/'):
                normalized_pattern = normalized_pattern[1:]

        spec = pathspec.PathSpec.from_lines('gitwildmatch', [normalized_pattern])
        
        matches = 0
        matching_files = []
        
        for f in manifest_data['files']:
            if f.get('status') == 'pending_review':
                # normalize path for matching
                rel_path = f['path'].replace('\\', '/')
                check_path = rel_path
                
                # Try to make relative to source root if possible
                if source_root and check_path.startswith(source_root):
                    check_path = check_path[len(source_root):]
                    if check_path.startswith('/'):
                        check_path = check_path[1:]

                if spec.match_file(check_path):
                    matches += 1
                    if len(matching_files) < 5:
                        matching_files.append(f['path'])
                        
        return jsonify({
            "count": matches, 
            "samples": matching_files
        })
        
    except Exception as e:
        logger.error(f"Error in detailed bulk preview: {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/api/bulk-exclude-apply", methods=["POST"])
def bulk_exclude_apply():
    """Apply bulk exclusion status to pending files."""
    import pathspec
    
    data = request.json
    pattern = data.get("pattern", "").strip()
    if not pattern:
        return jsonify({"success": False})
        
    try:
        config_manager = get_config_manager()
        work_path = config_manager.work_path
        manifest_path = work_path / "1_compass" / "manifest.json"
        
        if not manifest_path.exists():
             return jsonify({"success": False, "error": "Manifest not found"})
             
        with open(manifest_path) as f:
            manifest_data = json.load(f)
            
        source_root = manifest_data.get('source_root', '').replace('\\', '/')
        
        normalized_pattern = pattern.replace('\\', '/')
        # Robustness: Strip absolute path prefix if it matches source root
        if source_root and normalized_pattern.startswith(source_root):
            normalized_pattern = normalized_pattern[len(source_root):]
            if normalized_pattern.startswith('/'):
                normalized_pattern = normalized_pattern[1:]

        spec = pathspec.PathSpec.from_lines('gitwildmatch', [normalized_pattern])
        
        updated_count = 0
        
        for f in manifest_data['files']:
            if f.get('status') == 'pending_review':
                rel_path = f['path'].replace('\\', '/')
                check_path = rel_path
                
                if source_root and check_path.startswith(source_root):
                    check_path = check_path[len(source_root):]
                    if check_path.startswith('/'):
                        check_path = check_path[1:]

                if spec.match_file(check_path):
                    f['status'] = 'excluded'
                    updated_count += 1
                    
        # Recalculate counts
        manifest_data['approved_files'] = sum(1 for f in manifest_data['files'] if f.get('status') == 'approved')
        manifest_data['excluded_files'] = sum(1 for f in manifest_data['files'] if f.get('status') == 'excluded')
        manifest_data['pending_review'] = sum(1 for f in manifest_data['files'] if f.get('status') == 'pending_review')
        
        # Save manifest
        with open(manifest_path, 'w') as f:
            json.dump(manifest_data, f, indent=2)
        
        logger.info(f"Bulk exclusion applied: {updated_count} files excluded by pattern '{pattern}'")
        
        return jsonify({
            "success": True, 
            "count": updated_count
        })
    except Exception as e:
        logger.error(f"Error applying bulk exclusion: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/config", methods=["POST"])
def api_config_save():
    """API endpoint to update config."""
    config_manager = get_config_manager()
    
    try:
        updates = request.get_json()
        config = config_manager.update_config(updates)
        return jsonify({"success": True, "config": config})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


# =============================================================================
# Filter API Routes (New Review Logic)
# =============================================================================

@app.route("/api/filters/add", methods=["POST"])
def api_filters_add():
    """Add a review filter pattern."""
    data = request.json
    pattern = data.get("pattern", "").strip()
    if not pattern:
        return jsonify({"success": False, "error": "No pattern provided"}), 400
        
    try:
        config_manager = get_config_manager()
        work_path = config_manager.work_path
        manifest_path = work_path / "1_compass" / "manifest.json"
        
        with open(manifest_path) as f:
            manifest_data = json.load(f)
            
        source_root = manifest_data.get('source_root', '').replace('\\', '/')
        
        # Normalize pattern
        normalized_pattern = pattern.replace('\\', '/')
        if source_root and normalized_pattern.startswith(source_root):
            normalized_pattern = normalized_pattern[len(source_root):]
            if normalized_pattern.startswith('/'):
                normalized_pattern = normalized_pattern[1:]
            
        current_filters = manifest_data.get("review_filters", [])
        if normalized_pattern not in current_filters:
            current_filters.append(normalized_pattern)
            manifest_data["review_filters"] = current_filters
            
            with open(manifest_path, 'w') as f:
                json.dump(manifest_data, f, indent=2)
                
        # Feature: Add to persistent exclusions if requested
        if data.get("add_to_exclusions"):
            current_excl = config_manager.config.get("source", {}).get("exclude_directories", [])
            # normalized_pattern is already relative, safe to add
            if normalized_pattern not in current_excl:
                current_excl.append(normalized_pattern)
                config_manager.update_config({
                    "source": {"exclude_directories": current_excl}
                })
                
        return jsonify({"success": True, "filters": current_filters})
    except Exception as e:
        logger.error(f"Error adding filter: {e}")
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/filters/remove", methods=["POST"])
def api_filters_remove():
    """Remove a review filter pattern."""
    data = request.json
    pattern = data.get("pattern", "").strip()
    
    try:
        config_manager = get_config_manager()
        work_path = config_manager.work_path
        manifest_path = work_path / "1_compass" / "manifest.json"
        
        with open(manifest_path) as f:
            manifest_data = json.load(f)
            
        current_filters = manifest_data.get("review_filters", [])
        if pattern in current_filters:
            current_filters.remove(pattern)
            manifest_data["review_filters"] = current_filters
            
            with open(manifest_path, 'w') as f:
                json.dump(manifest_data, f, indent=2)
                
        return jsonify({"success": True, "filters": current_filters})
    except Exception as e:
        logger.error(f"Error removing filter: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/test-ollama", methods=["POST"])
def api_test_ollama():
    """Test Ollama connection."""
    data = request.get_json()
    host = data.get("host", "http://localhost:11434")
    
    try:
        response = requests.get(f"{host}/api/tags", timeout=5)
        response.raise_for_status()
        
        tags_data = response.json()
        models = [m.get("name", "") for m in tags_data.get("models", [])]
        
        return jsonify({
            "success": True,
            "models": models[:10]  # Limit to 10
        })
    except requests.exceptions.Timeout:
        return jsonify({"success": False, "error": "Connection timeout"})
    except requests.exceptions.ConnectionError:
        return jsonify({"success": False, "error": "Cannot connect to Ollama"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


@app.route("/api/health")
def api_health():
    """API health check endpoint."""
    return jsonify({"status": "healthy", "service": "docindianabones-ui"}), 200


@app.route("/api/compass-status")
def api_compass_status():
    """Get Compass discovery status."""
    try:
        config_manager = get_config_manager()
        work_path = config_manager.work_path
        
        # Check if compass has run
        discovery_log = work_path / "compass_discovery.json"
        if discovery_log.exists():
            with open(discovery_log, 'r') as f:
                compass_data = json.load(f)
            return jsonify({
                "status": "completed",
                "files_discovered": len(compass_data.get("files", [])),
                "last_run": compass_data.get("timestamp", "unknown")
            }), 200
        else:
            return jsonify({
                "status": "pending",
                "files_discovered": 0,
                "message": "Compass discovery has not been run yet"
            }), 200
    except Exception as e:
        logger.error(f"Error getting compass status: {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/api/manifest")
def api_manifest():
    """Get current manifest data."""
    try:
        config_manager = get_config_manager()
        work_path = config_manager.work_path
        
        manifest_file = work_path / "manifest.json"
        if manifest_file.exists():
            with open(manifest_file, 'r') as f:
                manifest = json.load(f)
            return jsonify(manifest), 200
        else:
            return jsonify({"files": [], "status": "empty"}), 200
    except Exception as e:
        logger.error(f"Error getting manifest: {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/api/events")
def api_events():
    """SSE endpoint for real-time updates."""
    client_id = str(uuid.uuid4())
    return create_sse_response(client_id)



# =============================================================================
# Application Startup
# =============================================================================

def init_app():
    """Initialize the application."""
    # Validate WORK_PATH
    config_manager = get_config_manager()
    
    if config_manager.is_valid:
        # Ensure config exists
        config_manager.ensure_config_exists()
        
        # Start file watcher
        watcher = start_file_watcher(config_manager.work_path)
        
        # Wire up file events to SSE
        event_emitter = get_event_emitter()
        watcher.add_listener(lambda e: event_emitter.emit_file_change(e.to_dict()))
        
        # Start SSE manager
        get_sse_manager().start()
        
        # Wire up pipeline events to SSE
        pipeline = get_pipeline_runner(config_manager.work_path)
        pipeline.add_listener(lambda s: event_emitter.emit_pipeline_status(s))
        
        logger.info(f"Application initialized with WORK_PATH: {config_manager.work_path}")
    else:
        logger.warning(f"WORK_PATH not configured: {config_manager.error_message}")


# Initialize on import (for gunicorn)
init_app()


# =============================================================================
# Main
# =============================================================================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
