<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/echo/admin/API_ROUTES.md
PROCESSED: 2026-01-17T04:30:18.488285
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/deployment (1.00), security/implementation (0.60), technical_architecture/architecture (0.40)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

"""
Admin API routes for TaskAgent management
Add these routes to Echo_Admin/app.py
"""

# Add these imports at top of app.py:
# from flask import jsonify
# These routes assume `echo` object is available globally

TASK_MANAGEMENT_ROUTES = """

# ============================================================================
# Task Management API - Queue, monitor, control background tasks
# ============================================================================

@app.route('/api/tasks/queue', methods=['POST'])
def queue_task():
    '''Queue a new background task'''
    data = request.json or {}
    
    work_type = data.get('work_type', 'analysis')
    instructions = data.get('instructions', '')
    priority = data.get('priority', 5)
    grounding = data.get('grounding', '')
    
    if not instructions:
        return jsonify({"error": "instructions required"}), 400
    
    task_id = echo.queue_task(
        work_type=work_type,
        instructions=instructions,
        priority=priority,
        grounding=grounding
    )
    
    return jsonify({
        "task_id": task_id,
        "status": "queued",
        "work_type": work_type,
        "priority": priority
    }), 201


@app.route('/api/tasks/<task_id>/status', methods=['GET'])
def get_task_status(task_id):
    '''Get status of a task'''
    status = echo.get_task_status(task_id)
    
    if status is None:
        return jsonify({"error": "task not found"}), 404
    
    return jsonify(status), 200


@app.route('/api/tasks/<task_id>/pause', methods=['POST'])
def pause_task(task_id):
    '''Pause a running task'''
    success = echo.pause_task(task_id)
    
    if not success:
        return jsonify({"error": "task not found or not running"}), 404
    
    return jsonify({"task_id": task_id, "action": "paused"}), 200


@app.route('/api/tasks/<task_id>/resume', methods=['POST'])
def resume_task(task_id):
    '''Resume a paused task'''
    success = echo.resume_task(task_id)
    
    if not success:
        return jsonify({"error": "task not found or not paused"}), 404
    
    return jsonify({"task_id": task_id, "action": "resumed"}), 200


@app.route('/api/tasks/<task_id>/cancel', methods=['POST'])
def cancel_task(task_id):
    '''Cancel a task'''
    success = echo.cancel_task(task_id)
    
    if not success:
        return jsonify({"error": "task not found"}), 404
    
    return jsonify({"task_id": task_id, "action": "cancelled"}), 200


@app.route('/api/tasks/queue', methods=['GET'])
def list_task_queue():
    '''List queued tasks (not yet running)'''
    queue_summary = [
        {
            "task_id": t.task_id[:8],
            "work_type": t.work_type,
            "priority": t.priority,
            "status": "queued"
        }
        for t in echo.task_queue
    ]
    
    return jsonify({
        "queued": queue_summary,
        "active_task_id": echo.active_task_id[:8] if echo.active_task_id else None,
        "total_completed": len(echo.completed_tasks)
    }), 200


@app.route('/api/tasks/all', methods=['GET'])
def list_all_tasks():
    '''List all known tasks (queued, running, completed)'''
    tasks = {
        "queued": [
            {"task_id": t.task_id[:8], "work_type": t.work_type, "priority": t.priority}
            for t in echo.task_queue
        ],
        "running": {
            echo.active_task_id[:8]: echo.get_task_status(echo.active_task_id)
        } if echo.active_task_id else {},
        "completed": echo.completed_tasks[:20]  # Last 20
    }
    
    return jsonify(tasks), 200


# ============================================================================
# Directive API - User priority interrupts
# ============================================================================

@app.route('/api/directive', methods=['POST'])
def create_directive():
    '''Queue a user directive (highest priority)'''
    data = request.json or {}
    
    directive = data.get('directive', '')
    if not directive:
        return jsonify({"error": "directive required"}), 400
    
    # Store as high-priority directive in memory
    try:
        from datetime import datetime
        directive_key = f"directive:pending:{datetime.utcnow().isoformat()}"
        echo.memory.store(directive_key, directive)
        
        return jsonify({
            "status": "directive_queued",
            "directive": directive[:100],
            "effect": "Current task will be paused, directive executed"
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/directives/pending', methods=['GET'])
def list_pending_directives():
    '''List pending directives'''
    try:
        # Search for directive:pending:* in memory
        results = echo.memory.search("directive:pending", include_content=True, limit=10)
        
        return jsonify({
            "pending_directives": results,
            "count": len(results) if isinstance(results, list) else 1
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ============================================================================
# Task Execution Dashboard - For monitoring
# ============================================================================

@app.route('/api/dashboard/tasks', methods=['GET'])
def task_dashboard():
    '''Dashboard summary of task execution'''
    active_status = None
    if echo.active_task_id and echo.active_task_id in echo.task_agents:
        active_status = echo.get_task_status(echo.active_task_id)
    
    return jsonify({
        "dashboard": {
            "active_task": active_status,
            "queued_count": len(echo.task_queue),
            "completed_count": len(echo.completed_tasks),
            "total_agents": len(echo.task_agents),
            "orchestrator_running": echo.running
        }
    }), 200
"""

