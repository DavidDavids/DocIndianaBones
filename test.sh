#!/usr/bin/env bash
# DocIndianaBones Test Runner
# Quick commands for running various test configurations

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

echo "📋 DocIndianaBones Test Runner"
echo "=============================="
echo ""

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
  echo "📦 Installing Playwright dependencies..."
  npm install @playwright/test
  npx playwright install
  echo ""
fi

# Command menu
case "${1:-help}" in
  all)
    echo "▶️  Running all Playwright tests..."
    npx playwright test
    ;;
  
  ui)
    echo "▶️  Running tests in UI mode (interactive)..."
    npx playwright test --ui
    ;;
  
  headed)
    echo "▶️  Running tests in headed mode (see browser)..."
    npx playwright test --headed
    ;;
  
  debug)
    echo "▶️  Running tests in debug mode..."
    npx playwright test --debug
    ;;
  
  dashboard)
    echo "▶️  Running dashboard tests only..."
    npx playwright test tests/playwright/dashboard.spec.ts
    ;;
  
  manifest)
    echo "▶️  Running manifest review tests only..."
    npx playwright test tests/playwright/manifest-review.spec.ts
    ;;
  
  dedup)
    echo "▶️  Running dedup composition tests only..."
    npx playwright test tests/playwright/dedup-composition.spec.ts
    ;;
  
  report)
    echo "▶️  Opening test report..."
    npx playwright show-report
    ;;
  
  coverage)
    echo "✅ Current Test Coverage:"
    echo "  Dashboard Tests: 14 tests"
    echo "  - Page load & initialization"
    echo "  - Queue displays & counts"
    echo "  - Blocking banner visibility"
    echo "  - Queue card highlighting"
    echo "  - Button state changes"
    echo "  - Navigation"
    echo "  - SSE structure"
    echo "  - Progress bar"
    echo ""
    echo "  Manifest Review Tests: 11 tests"
    echo "  - Interface display"
    echo "  - File info"
    echo "  - Buttons & forms"
    echo "  - Progress tracking"
    echo "  - Content preview"
    echo "  - Completion summary"
    echo "  - Auto-advance structure"
    echo ""
    echo "  Dedup Composition Tests: 15 tests"
    echo "  - Interface structure"
    echo "  - Multi-source layout"
    echo "  - Block selection"
    echo "  - Composition textarea"
    echo "  - LLM guidance"
    echo "  - Approve workflow"
    echo "  - API routes"
    echo "  - Keyboard shortcuts"
    echo "  - Queue management"
    echo ""
    echo "  Total: 40 structural tests"
    ;;
  
  *)
    echo "Usage: ./test.sh [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  all        Run all Playwright tests"
    echo "  ui         Run tests in interactive UI mode"
    echo "  headed     Run tests with browser visible"
    echo "  debug      Run tests in debug mode"
    echo "  dashboard  Run dashboard tests only"
    echo "  manifest   Run manifest review tests only"
    echo "  dedup      Run dedup composition tests only"
    echo "  report     Open HTML test report"
    echo "  coverage   Show test coverage summary"
    echo "  help       Show this help message"
    echo ""
    echo "Examples:"
    echo "  ./test.sh all"
    echo "  ./test.sh ui"
    echo "  ./test.sh dashboard"
    ;;
esac
