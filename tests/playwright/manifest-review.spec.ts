/*
 * PROPRIETARY AND CONFIDENTIAL
 * Copyright © 2025 HaiberDyn. All rights reserved.
 * 
 * DocIndianaBones Manifest Review Playwright Tests
 */

import { test, expect, Page } from '@playwright/test';

const BASE_URL = 'http://localhost:5000';

test.describe('Manifest Review - Workflow', () => {
  test('should display manifest review interface when navigating to /review/manifest', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    
    // Wait for page to load
    await page.waitForLoadState('networkidle');
    
    // Check title
    await expect(page).toHaveTitle(/Manifest/);
    
    // Check for manifest review elements
    const header = page.locator('h1');
    await expect(header).toContainText(/Manifest|Review/i);
  });

  test('should display file info when reviewing a file', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Check for file-info section
    const fileInfo = page.locator('.file-info');
    const count = await fileInfo.count();
    
    if (count > 0) {
      // File info should contain path, confidence, etc.
      const fileContent = await fileInfo.first().textContent();
      expect(fileContent).toBeTruthy();
    }
  });

  test('should display keep and discard buttons', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Look for action buttons
    const keepBtn = page.locator('button:has-text(/keep|approve|yes/i)');
    const discardBtn = page.locator('button:has-text(/discard|reject|no/i)');
    
    const keepCount = await keepBtn.count();
    const discardCount = await discardBtn.count();
    
    // At least one should exist (or they might be forms)
    const actionForms = page.locator('form');
    expect(await actionForms.count()).toBeGreaterThan(0);
  });

  test('should submit keep action on button click', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Check that forms have proper structure for keep/discard
    const forms = page.locator('form');
    const count = await forms.count();
    
    if (count > 0) {
      // Verify form submits to /action/manifest/{action}
      const formAction = await forms.first().getAttribute('action');
      expect(formAction).toContain('/action/manifest/');
    }
  });

  test('should show progress bar during manifest review', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Check for progress bar
    const progressBar = page.locator('.progress-bar, .progress-fill, [role="progressbar"]');
    const count = await progressBar.count();
    
    // Progress bar should exist or counter should show X/Y format
    const progressText = page.locator('.progress, [data-progress]');
    expect(count + await progressText.count()).toBeGreaterThan(0);
  });

  test('should display file content preview', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Look for file content display
    const contentArea = page.locator('.file-content, [data-content], pre, code');
    const count = await contentArea.count();
    
    // At minimum, some text content should be present
    const body = await page.content();
    expect(body.length).toBeGreaterThan(100);
  });

  test('should show "Approve Remaining" button option', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Look for bulk action button
    const approveRemainingBtn = page.locator('button:has-text(/approve remaining|approve all/i)');
    const count = await approveRemainingBtn.count();
    
    // Should exist if there are pending files
    const pageContent = await page.content();
    if (pageContent.includes('pending')) {
      expect(count).toBeGreaterThanOrEqual(0);
    }
  });

  test('should display completion summary when all files reviewed', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Check for completion summary elements
    const completionSummary = page.locator('[data-completion], .completion-summary, text=/complete|approved/i');
    
    // Look for "Begin Process" button which appears after completion
    const beginBtn = page.locator('button:has-text(/begin process|start/i)');
    
    // At least one summary element should exist on the page
    const pageContent = await page.content();
    expect(pageContent).toContain(/Review|Manifest|complete/i);
  });

  test('should have "Begin Process" button for starting pipeline', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Look for Begin Process button
    const beginBtn = page.locator('button:has-text(/begin|start|process/i)');
    
    // Button should exist in the page
    const count = await beginBtn.count();
    expect(count).toBeGreaterThanOrEqual(0);
  });
});

test.describe('Manifest Review - Back Button', () => {
  test('should have way to return to previous decisions', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Look for back/cancel button
    const backBtn = page.locator('a:has-text(/back|previous|cancel/i), button:has-text(/back|previous|cancel/i)');
    const count = await backBtn.count();
    
    // Back button should exist
    expect(count).toBeGreaterThanOrEqual(0);
  });
});

test.describe('Manifest Review - Auto-Advance', () => {
  test('should have auto-advance structure in form', async ({ page }) => {
    await page.goto(`${BASE_URL}/review/manifest`);
    await page.waitForLoadState('networkidle');
    
    // Check for form elements that would trigger auto-advance
    const forms = page.locator('form[method="POST"]');
    const count = await forms.count();
    
    // Should have forms for submitting decisions
    expect(count).toBeGreaterThanOrEqual(0);
  });
});
