/**
 * DocIndianaBones Review Keyboard Shortcuts
 * ==========================================
 * Keyboard navigation for efficient review workflow.
 * 
 * Copyright © 2025 HaiberDyn. All rights reserved.
 */

(function() {
    'use strict';
    
    // Keybindings
    const KEYS = {
        'k': 'keep',      // Keep item
        'd': 'discard',   // Discard item
        's': 'skip',      // Skip to next
        'm': 'merge',     // Merge (for dedup)
        'ArrowLeft': 'prev',
        'ArrowRight': 'next',
        'Escape': 'back'
    };
    
    // Track if we're in an input field
    function isTyping(e) {
        const tagName = e.target.tagName.toLowerCase();
        return tagName === 'input' || tagName === 'textarea' || tagName === 'select';
    }
    
    /**
     * Handle keyboard shortcuts
     */
    function handleKeypress(e) {
        // Ignore if typing in a form field
        if (isTyping(e)) return;
        
        const action = KEYS[e.key];
        if (!action) return;
        
        e.preventDefault();
        
        switch (action) {
            case 'keep':
            case 'discard':
            case 'skip':
            case 'merge':
                submitAction(action);
                break;
            case 'prev':
                navigatePrev();
                break;
            case 'next':
                navigateNext();
                break;
            case 'back':
                navigateBack();
                break;
        }
    }
    
    /**
     * Submit an action via the form
     */
    function submitAction(action) {
        const form = document.getElementById('review-form');
        const actionInput = document.getElementById('action-input');
        
        if (!form || !actionInput) {
            console.warn('Review form not found');
            return;
        }
        
        // Check if action is valid for this page
        const validActions = (form.dataset.validActions || '').split(',');
        if (validActions.length > 0 && !validActions.includes(action)) {
            showToast(`Action "${action}" not available here`, 'warning');
            return;
        }
        
        actionInput.value = action;
        
        // Visual feedback
        highlightButton(action);
        
        // Submit after short delay for visual feedback
        setTimeout(() => {
            form.submit();
        }, 150);
    }
    
    /**
     * Highlight the corresponding button
     */
    function highlightButton(action) {
        const btn = document.querySelector(`button[value="${action}"], .btn[data-action="${action}"]`);
        if (btn) {
            btn.classList.add('active');
            setTimeout(() => btn.classList.remove('active'), 150);
        }
    }
    
    /**
     * Navigate to previous item
     */
    function navigatePrev() {
        const prevLink = document.getElementById('prev-link') || 
                        document.querySelector('a[data-nav="prev"]');
        if (prevLink && !prevLink.classList.contains('disabled')) {
            window.location.href = prevLink.href;
        }
    }
    
    /**
     * Navigate to next item
     */
    function navigateNext() {
        const nextLink = document.getElementById('next-link') || 
                        document.querySelector('a[data-nav="next"]');
        if (nextLink && !nextLink.classList.contains('disabled')) {
            window.location.href = nextLink.href;
        }
    }
    
    /**
     * Navigate back to queue list
     */
    function navigateBack() {
        const backLink = document.getElementById('back-link') || 
                        document.querySelector('a[data-nav="back"]');
        if (backLink) {
            window.location.href = backLink.href;
        } else {
            window.history.back();
        }
    }
    
    /**
     * Show a toast notification
     */
    function showToast(message, type = 'info') {
        // Remove existing toasts
        const existing = document.querySelector('.toast');
        if (existing) existing.remove();
        
        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;
        toast.textContent = message;
        toast.style.cssText = `
            position: fixed;
            bottom: 20px;
            left: 50%;
            transform: translateX(-50%);
            padding: 12px 24px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text);
            z-index: 1000;
            animation: fadeIn 0.2s ease;
        `;
        
        document.body.appendChild(toast);
        
        setTimeout(() => {
            toast.style.animation = 'fadeOut 0.2s ease';
            setTimeout(() => toast.remove(), 200);
        }, 2000);
    }
    
    /**
     * Show keyboard hints
     */
    function showKeyboardHints() {
        const hints = document.createElement('div');
        hints.className = 'keyboard-hint';
        hints.innerHTML = `
            <kbd>K</kbd> Keep &nbsp;
            <kbd>D</kbd> Discard &nbsp;
            <kbd>S</kbd> Skip &nbsp;
            <kbd>←</kbd><kbd>→</kbd> Navigate
        `;
        document.body.appendChild(hints);
    }
    
    // Initialize
    document.addEventListener('DOMContentLoaded', function() {
        // Only add shortcuts on review pages
        if (document.querySelector('#review-form')) {
            document.addEventListener('keydown', handleKeypress);
            showKeyboardHints();
        }
    });
    
    // Add CSS animation
    const style = document.createElement('style');
    style.textContent = `
        @keyframes fadeIn {
            from { opacity: 0; transform: translateX(-50%) translateY(10px); }
            to { opacity: 1; transform: translateX(-50%) translateY(0); }
        }
        @keyframes fadeOut {
            from { opacity: 1; }
            to { opacity: 0; }
        }
        .btn.active {
            transform: scale(0.95);
            opacity: 0.8;
        }
    `;
    document.head.appendChild(style);
    
})();
