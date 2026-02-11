/**
 * DocIndianaBones Dashboard JavaScript
 * =====================================
 * SSE client for real-time dashboard updates.
 * 
 * Copyright © 2025 HaiberDyn. All rights reserved.
 */

(function () {
    'use strict';

    // Elements
    const statusDot = document.getElementById('pipeline-status-dot');
    const statusText = document.getElementById('pipeline-status-text');
    const progressBar = document.getElementById('pipeline-progress');
    const progressText = document.getElementById('pipeline-progress-text');
    const currentStage = document.getElementById('pipeline-stage');
    const currentFile = document.getElementById('pipeline-file');
    const queueBadges = document.querySelectorAll('.queue-count');
    const totalBadge = document.getElementById('total-count');

    let eventSource = null;
    let reconnectAttempts = 0;
    const maxReconnectAttempts = 10;
    const reconnectDelay = 3000;
    let lastActivityTime = null;

    // Update activity timer every second
    setInterval(function () {
        if (lastActivityTime && statusText && statusText.textContent.includes('Running')) {
            const now = Date.now();
            const elapsed = Math.floor((now - lastActivityTime) / 1000);
            const lastActivityEl = document.getElementById('last-activity');
            if (lastActivityEl) {
                if (elapsed < 60) {
                    lastActivityEl.textContent = `Last activity: ${elapsed}s ago`;
                } else {
                    lastActivityEl.textContent = `Last activity: ${Math.floor(elapsed / 60)}m ago`;
                }
            }
        }
    }, 1000);

    /**
     * Connect to SSE endpoint
     */
    function connect() {
        if (eventSource) {
            eventSource.close();
        }

        eventSource = new EventSource('/api/events');

        eventSource.onopen = function () {
            console.log('SSE connected');
            reconnectAttempts = 0;
        };

        eventSource.onerror = function (e) {
            console.error('SSE error:', e);
            eventSource.close();

            if (reconnectAttempts < maxReconnectAttempts) {
                reconnectAttempts++;
                console.log(`Reconnecting (${reconnectAttempts}/${maxReconnectAttempts})...`);
                setTimeout(connect, reconnectDelay);
            }
        };

        // Pipeline status updates
        eventSource.addEventListener('pipeline_status', function (e) {
            const data = JSON.parse(e.data);
            updatePipelineStatus(data);
        });

        // Queue count updates
        eventSource.addEventListener('queue_update', function (e) {
            const data = JSON.parse(e.data);
            updateQueueCounts(data.counts, data.total);
        });

        // File change notifications
        eventSource.addEventListener('file_change', function (e) {
            const data = JSON.parse(e.data);
            handleFileChange(data);
        });

        // Heartbeat
        eventSource.addEventListener('heartbeat', function (e) {
            // Connection is alive
        });

        // Stage progress updates (for pipeline stage indicators)
        eventSource.addEventListener('stage_progress', function (e) {
            const data = JSON.parse(e.data);
            updateStageProgress(data);
        });
    }

    /**
     * Update pipeline status display
     */
    function updatePipelineStatus(status) {
        if (!statusDot || !statusText) return;

        // Update status dot
        statusDot.className = 'status-dot ' + status.status;

        // Update status text
        const statusLabels = {
            'idle': 'Idle',
            'running': 'Running',
            'paused': 'Paused',
            'stopping': 'Stopping...',
            'completed': 'Completed',
            'error': 'Error'
        };
        statusText.textContent = statusLabels[status.status] || status.status;

        // Update activity timestamp
        if (status.status === 'running') {
            lastActivityTime = Date.now();
        }

        // Update current file display
        const currentFileEl = document.getElementById('current-file');
        if (currentFileEl && status.current_file) {
            currentFileEl.textContent = `Processing: ${status.current_file}`;
        } else if (currentFileEl && status.current_stage) {
            currentFileEl.textContent = `Stage: ${status.current_stage}`;
        }

        // Update progress
        if (progressBar && status.progress_percent !== undefined) {
            progressBar.style.width = status.progress_percent + '%';
            if (status.status === 'completed') {
                progressBar.classList.add('success');
            } else {
                progressBar.classList.remove('success');
            }
        }

        if (progressText) {
            progressText.textContent = `${status.files_processed} / ${status.files_total} files`;
        }

        // Update current stage/file
        if (currentStage) {
            currentStage.textContent = status.current_stage || '-';
        }

        if (currentFile) {
            currentFile.textContent = status.current_file || '-';
        }

        // Show/hide control buttons based on status
        updateControlButtons(status.status);

        // If status changed to paused_for_review, idle, or complete, force a queue refresh
        // This ensures the Review Block updates immediately when Compass finishes.
        if (['paused_for_review', 'idle', 'complete', 'completed', 'paused'].includes(status.status)) {
            // We use a small timeout to let the backend finish writing files if it just transitioned
            setTimeout(fetchQueueCounts, 500);
        }
    }

    /**
     * Update control button visibility
     */
    function updateControlButtons(status) {
        const startBtn = document.getElementById('btn-start');
        const stopBtn = document.getElementById('btn-stop');
        const pauseBtn = document.getElementById('btn-pause');
        const resumeBtn = document.getElementById('btn-resume');

        if (startBtn) startBtn.classList.toggle('hidden', status !== 'idle' && status !== 'completed');
        if (stopBtn) stopBtn.classList.toggle('hidden', status !== 'running');
        if (pauseBtn) pauseBtn.classList.toggle('hidden', status !== 'running');
        if (resumeBtn) resumeBtn.classList.toggle('hidden', status !== 'paused');
    }

    /**
     * Update queue count badges
     */
    function updateQueueCounts(counts, total) {
        queueBadges.forEach(badge => {
            const queueType = badge.dataset.queue;
            if (queueType && counts[queueType] !== undefined) {
                badge.textContent = counts[queueType];
                badge.classList.toggle('zero', counts[queueType] === 0);
            }
        });

        if (totalBadge) {
            totalBadge.textContent = total;
            totalBadge.classList.toggle('zero', total === 0);
        }
    }

    /**
     * Handle file change events
     */
    function handleFileChange(event) {
        // Refresh queue counts on queue file changes
        if (event.category === 'queue') {
            fetchQueueCounts();
        }

        // Optional: Show toast notification
        // showToast(`${event.event_type}: ${event.path}`);
    }

    /**
     * Fetch queue counts via API (fallback)
     */
    function fetchQueueCounts() {
        fetch('/api/stats')
            .then(response => response.json())
            .then(data => {
                updateQueueCounts(data.queues, data.total);
            })
            .catch(err => console.error('Failed to fetch stats:', err));
    }

    /**
     * Fetch and display pipeline logs
     */
    function fetchPipelineLogs() {
        fetch('/api/logs?lines=20')
            .then(response => response.json())
            .then(data => {
                const logsEl = document.getElementById('pipeline-logs');
                if (!logsEl) return;

                if (data.logs && data.logs.length > 0) {
                    logsEl.innerHTML = data.logs
                        .map(line => `<div>${escapeHtml(line)}</div>`)
                        .join('');
                    logsEl.scrollTop = logsEl.scrollHeight;
                } else if (!data.exists) {
                    logsEl.innerHTML = '<div style="color: #888;">No logs yet</div>';
                }
            })
            .catch(err => console.error('Failed to fetch logs:', err));
    }

    /**
     * Update process status indicator
     */
    function updateProcessStatus(status) {
        const statusEl = document.getElementById('process-status');
        if (!statusEl) return;

        if (status.status === 'running') {
            if (status.process_alive) {
                statusEl.innerHTML = `<span style="color: #4ade80;">✓ Running (PID: ${status.process_pid})</span>`;
            } else {
                statusEl.innerHTML = '<span style="color: #ff6b6b;">✗ Process died</span>';
            }
        } else if (status.status === 'idle') {
            statusEl.textContent = 'Not running';
        } else {
            statusEl.textContent = status.status;
        }
    }

    /**
     * Escape HTML to prevent injection
     */
    function escapeHtml(text) {
        const map = {
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#039;'
        };
        return text.replace(/[&<>"']/g, m => map[m]);
    }

    /**
     * Fetch pipeline status via API (fallback)
     */
    function fetchPipelineStatus() {
        fetch('/pipeline/status')
            .then(response => response.json())
            .then(data => {
                updatePipelineStatus(data);
                updateProcessStatus(data);
            })
            .catch(err => console.error('Failed to fetch status:', err));
    }

    /**
     * Update stage progress indicators
     */
    function updateStageProgress(data) {
        if (!data.stage && !data.status) return;

        // Update stage element with ID matching pipeline stage name (compass, excavator, etc.)
        if (data.stage) {
            const stageElement = document.getElementById('stage-' + data.stage);
            if (stageElement) {
                // Update count if provided
                if (data.count !== undefined) {
                    stageElement.textContent = data.count;
                }
            }

            // Update stage icon status class
            const stageContainer = stageElement?.closest('li');
            if (stageContainer) {
                const stageIcon = stageContainer.querySelector('.stage-icon');
                if (stageIcon) {
                    // Remove previous status classes
                    stageIcon.classList.remove('pending', 'running', 'complete', 'error');
                    // Add current status
                    if (data.status) {
                        stageIcon.classList.add(data.status);
                    }
                }
            }
        }

        // Update progress bar and text if progress data is provided
        if (data.files_total !== undefined && data.files_processed !== undefined) {
            const progressBar = document.getElementById('progress-fill');
            const progressCurrent = document.getElementById('progress-current');
            const progressPercent = document.getElementById('progress-percent');

            const percent = data.files_total > 0 ? Math.round(data.files_processed / data.files_total * 100) : 0;

            if (progressBar) {
                progressBar.style.width = percent + '%';
            }
            if (progressCurrent) {
                progressCurrent.textContent = `${data.files_processed}/${data.files_total} items processed`;
            }
            if (progressPercent) {
                progressPercent.textContent = percent + '%';
            }
        }

        // Update current stage display
        if (data.current_stage) {
            const currentStageEl = document.getElementById('current-activity');
            if (currentStageEl) {
                currentStageEl.innerHTML = `<div>Stage: <strong>${data.current_stage.replace('_', ' ').toUpperCase()}</strong></div>`;
                lastActivityTime = Date.now();
            }
        }

        // Show error message if present
        if (data.error_message) {
            const errorEl = document.getElementById('error-message');
            if (errorEl) {
                errorEl.textContent = data.error_message;
            }
        }
    }


    // Initialize on page load
    document.addEventListener('DOMContentLoaded', function () {
        // Connect to SSE
        connect();

        // Initial fetch as fallback
        fetchQueueCounts();
        fetchPipelineStatus();
        fetchPipelineLogs();

        // Periodic refresh as fallback (shorter interval for responsiveness)
        setInterval(fetchQueueCounts, 5000);
        setInterval(fetchPipelineStatus, 2000);
        setInterval(fetchPipelineLogs, 2000);  // Update logs every 2 seconds
    });

    // Cleanup on page unload
    window.addEventListener('beforeunload', function () {
        if (eventSource) {
            eventSource.close();
        }
    });

})();
