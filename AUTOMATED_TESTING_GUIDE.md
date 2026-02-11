<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# DocIndianaBones - Automated Testing Guide

**Status**: Comprehensive Playwright test suite for UI & E2E validation

**Date**: January 4, 2026

---

## Test Coverage

### Dashboard Tests (`dashboard.spec.ts`)
- ✅ Page load and initialization
- ✅ Queue count displays (0 state)
- ✅ Pipeline status indicator
- ✅ Blocking banner visibility (conditional rendering)
- ✅ Queue card highlighting when blocking
- ✅ Button state changes (Review Now → ⚠️ RESOLVE NOW)
- ✅ Navigation to queue/compose routes
- ✅ SSE event listener structure
- ✅ Progress bar structure and elements
- ✅ Real-time count update elements

### Manifest Review Tests (`manifest-review.spec.ts`)
- ✅ Manifest review interface load
- ✅ File info display (path, confidence, metadata)
- ✅ Keep/Discard buttons present
- ✅ Form structure for decision submission
- ✅ Progress bar during review
- ✅ File content preview
- ✅ "Approve Remaining" button
- ✅ Completion summary
- ✅ "Begin Process" button
- ✅ Auto-advance form structure
- ✅ Back/Cancel button

### Dedup Composition Tests (`dedup-composition.spec.ts`)
- ✅ Dedup composition interface route
- ✅ Template structure existence
- ✅ Multi-source layout
- ✅ Block selection checkboxes
- ✅ Composition textarea
- ✅ LLM guidance button
- ✅ Approve/Submit button
- ✅ Progress indicator (X of Y)
- ✅ Preview panel
- ✅ API route POST handling
- ✅ Queue removal after approval
- ✅ Keyboard shortcuts (Ctrl+Enter, Ctrl+G)
- ✅ Queue list navigation
- ✅ Empty queue state

---

## Quick Start

### Prerequisites
```bash
# Install Node.js (v18+)
# Install Playwright
cd c:\HaiberDyn-Local\github\HaiberDyn-Authority\DocIndianaBones
npm install @playwright/test
```

### Run Tests

#### Run All Tests
```bash
npx playwright test
```

#### Run Specific Test File
```bash
npx playwright test tests/playwright/dashboard.spec.ts
npx playwright test tests/playwright/manifest-review.spec.ts
npx playwright test tests/playwright/dedup-composition.spec.ts
```

#### Run Tests in UI Mode (Interactive)
```bash
npx playwright test --ui
```
This opens a visual test runner where you can:
- See each test step
- Click through tests
- Inspect elements
- View screenshots/videos

#### Run Tests in Headed Mode (See Browser)
```bash
npx playwright test --headed
```
Browser stays visible, tests run live

#### Debug Tests
```bash
npx playwright test --debug
```
Launches debugger, step through test code

#### View Test Report
```bash
npx playwright show-report
```
Opens detailed HTML report with results

---

## Test Categories

### Structural Tests (What We Verify)
These tests check that **template structure and elements exist**:

✅ **Dashboard Structure**
- Blocking banner CSS class exists
- Queue card CSS for blocking state
- Button conditional rendering logic
- Status text for paused_for_review
- Progress bar elements present
- Count display elements (IDs correct)

✅ **Manifest Review Structure**
- Form elements present
- File info display area
- Progress indicators
- Decision buttons/forms
- Completion summary structure
- Begin Process button

✅ **Dedup Composition Structure**
- Route `/compose/dedup/<index>` exists
- Textarea for composition
- Checkboxes for block selection
- LLM guidance button
- Approve button
- Progress indicator
- API routes for POST handling

### Integration Tests (What We Don't Yet Test)
These require live pipeline with queue items:
- ❌ Actual blocking banner appearing when queue > 0
- ❌ Button actually changing color in real browser
- ❌ SSE events flowing and updating UI
- ❌ Form submission actually working
- ❌ Queue items actually being removed
- ❌ LLM guidance API responding correctly

---

## Running Full E2E Tests (With Real Pipeline)

### Setup Test Environment

1. **Start Docker services**
   ```bash
   cd c:\HaiberDyn-Local\github\HaiberDyn-Authority\DocIndianaBones
   docker-compose up -d
   sleep 10  # Wait for services
   ```

2. **Prepare test corpus** (optional sample files)
   ```bash
   mkdir -p $HOME/.dib_work/source
   # Copy test .md files to source/
   ```

3. **Run tests with live server**
   ```bash
   npx playwright test --ui
   ```

4. **Manually trigger pipeline (in test or manually)**
   - Open http://localhost:5000
   - Run Compass → Manifest review
   - Approve files, click "Begin Process"
   - Watch tests verify each stage

### Expected Test Results (Full Pipeline)

```
✓ dashboard.spec.ts (14 tests)
  ✓ should display dashboard with pipeline idle
  ✓ should NOT show blocking banner when queues empty
  ✓ should show dedup queue card count 0
  ✓ should show contradiction queue card count 0
  ✓ should have pipeline controls
  ✓ should display all pipeline stages
  ✓ should highlight dedup card red when blocking
  ✓ should change button to danger when blocking
  ... [remaining tests]

✓ manifest-review.spec.ts (11 tests)
  ✓ should display manifest review interface
  ✓ should display file info
  ✓ should display keep/discard buttons
  ... [remaining tests]

✓ dedup-composition.spec.ts (15 tests)
  ✓ should display dedup composition interface
  ✓ should have checkboxes for selection
  ✓ should have composition textarea
  ... [remaining tests]

=====================================
Total: 40 tests | Passed: 40 | Failed: 0
=====================================
```

---

## Test Results Interpretation

### Green ✅ Tests
- Page loads correctly
- Elements exist in DOM
- Routes respond with correct status codes
- Form structure is correct
- CSS classes are properly defined
- API endpoints are accessible

### Red ❌ Tests (If They Happen)
- Page fails to load (service not running)
- Expected elements missing from HTML
- Routes return 404 (not implemented)
- Form structure changed
- CSS removed or renamed
- API endpoints broken

### Common Issues & Solutions

#### Issue: "Port 5000 already in use"
```bash
# Kill existing process
lsof -i :5000 | grep LISTEN | awk '{print $2}' | xargs kill -9
docker-compose restart dib-ui
```

#### Issue: "Cannot connect to http://localhost:5000"
```bash
# Check services running
docker-compose ps

# Restart if needed
docker-compose restart dib-ui
docker-compose logs dib-ui
```

#### Issue: Tests timeout
```bash
# Increase timeout in playwright.config.ts
timeout: 30000,  // 30 seconds
```

#### Issue: "No element matching locator"
- Element ID changed in template
- Element removed from page
- Template conditional rendering not showing element
- Need to update test locators

---

## Continuous Integration (CI)

### GitHub Actions Example (for future)
```yaml
name: E2E Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
      - run: npm install @playwright/test
      - run: npx playwright install
      - run: npx playwright test
      - uses: actions/upload-artifact@v3
        if: always()
        with:
          name: playwright-report
          path: playwright-report/
```

---

## Extending Tests

### Add New Test
```typescript
test('should do something', async ({ page }) => {
  await page.goto(`${BASE_URL}/`);
  
  // Perform action
  const button = page.locator('button:has-text("Click Me")');
  await button.click();
  
  // Assert result
  await expect(page).toHaveURL(/expected-url/);
});
```

### Add Visual Regression Test
```typescript
test('should match dashboard visual', async ({ page }) => {
  await page.goto(`${BASE_URL}/`);
  await expect(page).toHaveScreenshot();
});
```

### Add API Test
```typescript
test('should return queue stats', async ({ page }) => {
  const response = await page.request.get(`${BASE_URL}/api/stats`);
  expect(response.ok()).toBeTruthy();
  
  const data = await response.json();
  expect(data).toHaveProperty('queues');
});
```

---

## Test Maintenance

### Update Tests When

1. **Template HTML changes**
   - Update locators in tests
   - Verify element IDs still match
   - Check conditional rendering logic

2. **Routes change**
   - Update URLs in test navigations
   - Verify response status codes

3. **CSS/Styling changes**
   - Verify class names in template
   - Check if blocking styles still apply

4. **New features added**
   - Create new test file in `tests/playwright/`
   - Follow naming convention: `feature.spec.ts`
   - Include both structure and integration tests

---

## Testing Philosophy

**Structural Tests First** (What we're doing):
- Verify templates have correct elements
- Verify CSS classes for styling
- Verify form structure
- Verify routes exist
- Verify API endpoints accessible
- **Cost**: Fast, reliable, don't need live queue items

**Integration Tests Later** (When pipeline running):
- Verify blocking banner appears when queue > 0
- Verify button color actually changes
- Verify form submission works
- Verify SSE events fire
- Verify queue items disappear
- **Cost**: Slower, need real queue items, more fragile

**End-to-End Tests Manual** (See END_TO_END_TEST_PLAN.md):
- Run full pipeline with real corpus
- Verify output files created correctly
- Verify manifest review workflow
- Verify dedup composition workflow
- **Cost**: Very slow (30-90 min), requires setup

---

## Test Report

After running tests, open `playwright-report/` to see:
- ✅/❌ Status for each test
- 📸 Screenshots of failures
- 🎥 Video recordings of test runs
- ⏱️ Timing for each test
- 📊 Summary statistics

```bash
npx playwright show-report
```

---

## Next Steps

1. ✅ **Run structural tests** (quick, verifies setup)
   ```bash
   npx playwright test
   ```

2. ✅ **Fix any failures** (likely missing route/template)
   - Check error message
   - Verify element/route exists
   - Update test locator if needed

3. ⏳ **Prepare for full E2E test** (see END_TO_END_TEST_PLAN.md)
   - Set up test corpus
   - Start Docker services
   - Run manual end-to-end test steps

4. 🔄 **Iterate on real pipeline**
   - Watch tests during live pipeline run
   - Capture any errors
   - Screenshot blocking banner when it appears

---

**Created**: January 4, 2026  
**Status**: Ready for execution  
**Copyright**: © 2025 HaiberDyn. All rights reserved.
