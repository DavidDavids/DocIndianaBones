/**
 * DocIndianaBones Setup Wizard JavaScript
 * ========================================
 * Form validation, navigation, and API tests.
 * 
 * Copyright © 2025 HaiberDyn. All rights reserved.
 */

(function() {
    'use strict';
    
    /**
     * Form validation rules per step
     */
    const VALIDATORS = {
        source: function() {
            const path = document.getElementById('source_path');
            if (!path || !path.value.trim()) {
                showError(path, 'Source path is required');
                return false;
            }
            clearError(path);
            return true;
        },
        
        extensions: function() {
            const extensions = document.getElementById('extensions');
            if (!extensions || !extensions.value.trim()) {
                showError(extensions, 'At least one extension is required');
                return false;
            }
            // Validate format (comma or newline separated, starts with dot)
            const exts = parseList(extensions.value);
            for (const ext of exts) {
                if (!ext.startsWith('.')) {
                    showError(extensions, `Extension "${ext}" must start with a dot (e.g., .md)`);
                    return false;
                }
            }
            clearError(extensions);
            return true;
        },
        
        exclusions: function() {
            // Exclusions are optional, always valid
            return true;
        },
        
        keywords: function() {
            const keywords = document.getElementById('keywords');
            if (!keywords || !keywords.value.trim()) {
                showError(keywords, 'At least one keyword is required');
                return false;
            }
            clearError(keywords);
            return true;
        },
        
        thresholds: function() {
            const relevance = document.getElementById('threshold_relevance');
            const dedup = document.getElementById('threshold_dedup');
            
            if (!validateRange(relevance, 0, 1, 'Relevance threshold')) return false;
            if (!validateRange(dedup, 0, 1, 'Dedup threshold')) return false;
            
            return true;
        },
        
        ollama: function() {
            const url = document.getElementById('ollama_url');
            const model = document.getElementById('ollama_model');
            
            if (!url || !url.value.trim()) {
                showError(url, 'Ollama URL is required');
                return false;
            }
            if (!model || !model.value.trim()) {
                showError(model, 'Model name is required');
                return false;
            }
            
            clearError(url);
            clearError(model);
            return true;
        },
        
        output: function() {
            const path = document.getElementById('output_path');
            if (!path || !path.value.trim()) {
                showError(path, 'Output path is required');
                return false;
            }
            clearError(path);
            return true;
        },
        
        review: function() {
            // Review step is always valid
            return true;
        }
    };
    
    /**
     * Validate a numeric range
     */
    function validateRange(input, min, max, label) {
        if (!input) return true;
        
        const val = parseFloat(input.value);
        if (isNaN(val) || val < min || val > max) {
            showError(input, `${label} must be between ${min} and ${max}`);
            return false;
        }
        clearError(input);
        return true;
    }
    
    /**
     * Parse comma/newline separated list
     */
    function parseList(text) {
        return text
            .split(/[,\n]/)
            .map(s => s.trim())
            .filter(s => s.length > 0);
    }
    
    /**
     * Show error for an input field
     */
    function showError(input, message) {
        if (!input) return;
        
        input.classList.add('error');
        
        // Find or create error message element
        let errorEl = input.parentElement.querySelector('.error-message');
        if (!errorEl) {
            errorEl = document.createElement('div');
            errorEl.className = 'error-message';
            input.parentElement.appendChild(errorEl);
        }
        errorEl.textContent = message;
    }
    
    /**
     * Clear error for an input field
     */
    function clearError(input) {
        if (!input) return;
        
        input.classList.remove('error');
        
        const errorEl = input.parentElement.querySelector('.error-message');
        if (errorEl) {
            errorEl.remove();
        }
    }
    
    /**
     * Test Ollama connection
     */
    async function testOllamaConnection() {
        const url = document.getElementById('ollama_url');
        const model = document.getElementById('ollama_model');
        const statusEl = document.getElementById('ollama-status');
        const testBtn = document.getElementById('test-ollama');
        
        if (!url || !model || !statusEl) return;
        
        // Disable button during test
        if (testBtn) {
            testBtn.disabled = true;
            testBtn.textContent = 'Testing...';
        }
        
        statusEl.className = 'status-indicator testing';
        statusEl.textContent = 'Testing connection...';
        
        try {
            const response = await fetch('/api/test-ollama', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    url: url.value,
                    model: model.value
                })
            });
            
            const data = await response.json();
            
            if (data.success) {
                statusEl.className = 'status-indicator success';
                statusEl.innerHTML = `✓ Connected! Models available: ${data.models.slice(0, 3).join(', ')}`;
            } else {
                statusEl.className = 'status-indicator error';
                statusEl.textContent = `✗ ${data.error}`;
            }
        } catch (err) {
            statusEl.className = 'status-indicator error';
            statusEl.textContent = `✗ Network error: ${err.message}`;
        } finally {
            if (testBtn) {
                testBtn.disabled = false;
                testBtn.textContent = 'Test Connection';
            }
        }
    }
    
    /**
     * Handle form submission with validation
     */
    function handleFormSubmit(e) {
        const form = e.target;
        const step = form.dataset.step;
        
        if (step && VALIDATORS[step]) {
            if (!VALIDATORS[step]()) {
                e.preventDefault();
                return false;
            }
        }
        
        return true;
    }
    
    /**
     * Setup change tracking for unsaved changes warning
     */
    function setupChangeTracking(form) {
        let hasChanges = false;
        
        form.querySelectorAll('input, textarea, select').forEach(input => {
            input.addEventListener('change', () => {
                hasChanges = true;
            });
            input.addEventListener('input', () => {
                hasChanges = true;
            });
        });
        
        window.addEventListener('beforeunload', (e) => {
            if (hasChanges) {
                e.preventDefault();
                e.returnValue = 'You have unsaved changes. Are you sure you want to leave?';
            }
        });
        
        // Clear flag on form submit
        form.addEventListener('submit', () => {
            hasChanges = false;
        });
    }
    
    /**
     * Initialize wizard UI enhancements
     */
    function initWizard() {
        // Find setup form
        const form = document.querySelector('form[data-step]');
        if (!form) return;
        
        // Add submit handler
        form.addEventListener('submit', handleFormSubmit);
        
        // Setup change tracking
        setupChangeTracking(form);
        
        // Add Ollama test button handler
        const testBtn = document.getElementById('test-ollama');
        if (testBtn) {
            testBtn.addEventListener('click', (e) => {
                e.preventDefault();
                testOllamaConnection();
            });
        }
        
        // Auto-save on blur for text inputs
        form.querySelectorAll('input[type="text"], textarea').forEach(input => {
            input.addEventListener('blur', () => {
                clearError(input);
            });
        });
    }
    
    /**
     * Preview file counts based on settings
     */
    async function previewFileCounts() {
        const previewEl = document.getElementById('file-preview');
        if (!previewEl) return;
        
        previewEl.textContent = 'Calculating...';
        
        try {
            const response = await fetch('/api/preview-files');
            const data = await response.json();
            
            if (data.error) {
                previewEl.textContent = `Error: ${data.error}`;
            } else {
                previewEl.innerHTML = `
                    <strong>${data.total_files}</strong> files match your criteria
                    <br>
                    <small>Estimated processing time: ~${data.estimated_time}</small>
                `;
            }
        } catch (err) {
            previewEl.textContent = `Error: ${err.message}`;
        }
    }
    
    // Initialize on DOM ready
    document.addEventListener('DOMContentLoaded', initWizard);
    
    // Export for external use
    window.DIBSetup = {
        testOllamaConnection,
        previewFileCounts,
        validateRange,
        parseList
    };
    
})();
