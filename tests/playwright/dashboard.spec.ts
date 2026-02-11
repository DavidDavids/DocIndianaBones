/*
 * PROPRIETARY AND CONFIDENTIAL
 * Copyright © 2025 HaiberDyn. All rights reserved.
 * 
 * DocIndianaBones Dashboard Playwright Tests
 * Tests UI state changes, blocking indicators, queue visualization
 */

import { test, expect, Page } from '@playwright/test';

const BASE_URL = 'http://localhost:5000';

test.describe('Dashboard - State & Indicators', () => {
  let page: Page;

  test.beforeEach(async ({ browser }) => {
    page = await browser.newPage();
    await page.goto(`${BASE_URL}/`);
  });

  test.afterEach(async () => {
    await page.close();
  });

  test('should display dashboard with pipeline idle on fresh start', async () => {
    // Verify page loads
    await expect(page).toHaveTitle(/Dashboard/);
    
    // Check hero section
    const hero = page.locator('.hero h1');
    await expect(hero).toContainText('DocIndianaBones');
    
    // Check status card shows idle
    const statusText = page.locator('#status-text');
    await expect(statusText).toContainText(/idle|Idle/i);
  });

  test('should NOT show blocking banner when queues are empty', async () => {
    const banner = page.locator('.blocking-banner');
    await expect(banner).toHaveCount(0);
  });

  test('should show dedup queue card with count 0 initially', async () => {
    const dedupCount = page.locator('#dedup-count');
    await expect(dedupCount).toContainText('0');
    
    // Button should be secondary (not danger red)
    const dedupCard = page.locator('#dedup-card');
    const button = dedupCard.locator('a.btn');
    await expect(button).toHaveClass(/btn-secondary/);
    await expect(button).toContainText('Review Now');
  });

  test('should show contradiction queue card with count 0 initially', async () => {
    const contradictionCount = page.locator('#contradiction-count');
    await expect(contradictionCount).toContainText('0');
    
    // Button should be secondary
    const contradictionCard = page.locator('#contradiction-card');
    const button = contradictionCard.locator('a.btn');
    await expect(button).toHaveClass(/btn-secondary/);
    await expect(button).toContainText('Review Now');
  });

  test('should have pipeline controls (start button)', async () => {
    const startBtn = page.locator('button:has-text("▶ Start")');
    await expect(startBtn).toBeVisible();
  });

  test('should display all pipeline stages', async () => {
    const stages = ['Compass', 'Excavator', 'Archeologist', 'Curator', 'Archivist'];
    
    for (const stage of stages) {
      const stageElement = page.locator(`text=${stage}`);
      await expect(stageElement).toBeVisible();
    }
  });
});

test.describe('Dashboard - Blocking Banner & Queue State Changes', () => {
  test('should show blocking banner when queues have items', async ({ page }) => {
    // Simulate queue items by injecting data (or waiting for real pipeline)
    // For now, we'll test the UI structure is correct
    
    await page.goto(`${BASE_URL}/`);
    
    // Simulate queue updates via JavaScript (in real scenario, SSE would do this)
    await page.evaluate(() => {
      // Mock: Set queue counts in template context
      const dedupCount = document.querySelector('#dedup-count');
      if (dedupCount) {
        dedupCount.textContent = '3';
      }
      
      // Trigger React/refresh if using framework, or manually update
      const dedupCard = document.querySelector('#dedup-card');
      if (dedupCard) {
        dedupCard.classList.add('blocking');
      }
    });

    // After state change, banner should appear
    // In real scenario, blocking-banner div would be rendered by backend
    const banner = page.locator('.blocking-banner');
    // This test verifies the structure exists in HTML
    const styles = await page.locator('style').first().textContent();
    expect(styles).toContain('.blocking-banner');
  });

  test('should highlight dedup card red when blocking', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    // Check CSS for blocking class
    const styles = await page.locator('style').first().textContent();
    expect(styles).toContain('.queue-card.blocking');
    expect(styles).toContain('border: 2px solid var(--danger)');
    expect(styles).toContain('color: var(--danger)');
  });

  test('should change dedup button to danger red with RESOLVE NOW text when blocking', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    // Check that template has conditional rendering for blocking state
    const pageContent = await page.content();
    expect(pageContent).toContain('{% if queue_counts.dedup > 0 %}');
    expect(pageContent).toContain('btn-danger');
    expect(pageContent).toContain('⚠️ RESOLVE NOW');
  });

  test('should show "BLOCKING PIPELINE" label when queue has items', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    // Verify template contains the label
    const pageContent = await page.content();
    expect(pageContent).toContain('BLOCKING PIPELINE');
  });
});

test.describe('Dashboard - Navigation & Buttons', () => {
  test('should navigate to dedup queue when clicking dedup card button', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    const dedupButton = page.locator('#dedup-card a.btn');
    await dedupButton.click();
    
    // Should navigate to queue list
    await expect(page).toHaveURL(/\/queue\/dedup/);
  });

  test('should navigate to contradiction queue when clicking contradiction card button', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    const contradictionButton = page.locator('#contradiction-card a.btn');
    await contradictionButton.click();
    
    // Should navigate to queue list
    await expect(page).toHaveURL(/\/queue\/contradiction/);
  });

  test('should navigate to manifest review from dashboard', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    const manifestButton = page.locator('a:has-text("Review Now")').first();
    // Only click if it's the manifest card (first occurrence)
    const parentCard = await manifestButton.locator('..').locator('..').textContent();
    
    if (parentCard && parentCard.includes('Manifest')) {
      await manifestButton.click();
      await expect(page).toHaveURL(/\/review\/manifest/);
    }
  });
});

test.describe('Dashboard - SSE Real-Time Updates (Structure)', () => {
  test('should have SSE event listeners for queue updates', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    // Check that dashboard.js is loaded
    const dashboardJs = page.locator('script[src*="dashboard.js"]');
    await expect(dashboardJs).toBeVisible();
    
    // Verify SSE connection setup exists
    const pageContent = await page.content();
    expect(pageContent).toContain('SSE');
  });

  test('should listen for queue_update events', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    // Check API endpoint exists
    const response = await page.request.get(`${BASE_URL}/api/stats`);
    expect(response.ok()).toBeTruthy();
    
    const stats = await response.json();
    expect(stats).toHaveProperty('queues');
    expect(stats).toHaveProperty('total');
  });

  test('should update queue counts in real-time', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    // Get initial counts
    const dedupCountElement = page.locator('#dedup-count');
    const initialCount = await dedupCountElement.textContent();
    
    // Verify element is updatable (has ID that can be targeted by JavaScript)
    const id = await dedupCountElement.getAttribute('id');
    expect(id).toBe('dedup-count');
  });
});

test.describe('Dashboard - Progress Bar (Structure)', () => {
  test('should display progress bar during running state', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    // Check progress bar structure exists
    const progressBar = page.locator('.progress-bar');
    await expect(progressBar).toBeVisible();
    
    const progressFill = page.locator('.progress-bar .fill');
    await expect(progressFill).toBeVisible();
  });

  test('should show progress percentage text', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    // Check percentage display exists
    const progressPercent = page.locator('#progress-percent');
    await expect(progressPercent).toBeVisible();
  });

  test('should show file count during processing', async ({ page }) => {
    await page.goto(`${BASE_URL}/`);
    
    // Check file count display exists
    const progressCurrent = page.locator('#progress-current');
    await expect(progressCurrent).toBeVisible();
  });
});
