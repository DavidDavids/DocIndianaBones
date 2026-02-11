<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/CODING_STANDARDS.md
PROCESSED: 2026-01-17T16:55:28.225356
NOTE: Original source file may no longer exist at this location.
-->

# HaiberDyn Coding Standards

> **TAGS**: technical_architecture/implementation (1.00), operations/testing (0.80), logic_flows/requirements (0.40)

> **TYPE**: detail

# HaiberDyn Coding Standards

**Purpose:** Define mandatory coding standards and execution guidelines for all development agents.

**Status:** ✅ Active (inherited from Coding_Directives.md, consolidated Dec 19, 2025)

---

## Core Principles

All code must adhere to these non-negotiable principles:

### 1. Determinism
- Ensure all operations are **predictable and repeatable**
- No randomness without explicit seeding and documentation
- All side effects must be explicit and testable

### 2. Separation of Concerns
- Maintain **clear boundaries** between different areas of functionality
- Each module should have a single, well-defined responsibility
- Dependencies must be explicit and documented

### 3. Composability
- **Design components to be easily combined and reused**
- Avoid monolithic designs
- Favor small, focused services over large, tangled ones
- Enable right-sized, consumable services

### 4. Clarity & Maintainability
- Code must be **clean, modular, and testable**
- Readability is a non-negotiable requirement
- Prioritize clarity over cleverness
- Future maintainers should understand intent, not just mechanics

---

## General Guidelines

### Code Organization
- Ensure all code is **clean, modular, and testable**
- Use modular and testable designs to facilitate agent integration
- Maintain minimal, clean, and modular configurations
- Avoid ambiguous operations; ensure all actions are deterministic
- Explicitly document all configurations and avoid hidden logic

### Design Requirements
- **Right-sized services** that concentrate areas of cohesion
- Maintain **separation of concerns** and composability
- Avoid monolithic designs; favor small, focused modules
- Design for extensibility and future reuse (Substrate pattern: enhanced when needs unlock reusability)

### Documentation Requirements
- Document all configurations explicitly
- Document all non-obvious design decisions
- Include examples for complex functionality
- Maintain inline comments for unclear logic (but prefer clear code over comments)

---

## Testing Requirements

### Mandatory Testing
- **Write tests for all new features and bug fixes**
- **All tests must pass before submitting changes**
- Use mock data or isolated environments (never impact production)
- Achieve documented coverage targets (minimum 80% for critical paths)

### Testing Strategy
- **Positive Testing**: Validate expected behavior under normal conditions
- **Negative Testing**: Test edge cases, invalid inputs, and failure scenarios
- **Integration Testing**: Validate component interactions
- **Performance Testing**: Validate against performance requirements

### Safe Stopping Conditions
Stop and request human input if:
- A test suite fails and cannot be fixed by straightforward application of specs
- The repository structure diverges from the expected layout
- There is a direct conflict between master plan and specs
- Performance degrades unexpectedly or significantly

---

## Continuous Execution Guidelines

### Entry & Ordering
1. Start with the **lowest-numbered phase** whose spec is not archived
2. For each phase:
   - Open the corresponding `spec_phaseN.md` file
   - Follow its instructions fully
   - Implement all required code, tests, documentation, and integration steps
   - Run tests and integration checks described in spec
   - Verify integration with existing systems before moving forward

### Phase Completion Criteria
- ✅ All code written and tested
- ✅ All tests pass (unit + integration + performance)
- ✅ Documentation complete and accurate
- ✅ Integration complete and verified
- ✅ Approved by David (gate approval)

---

## Code Style & Structure

### Naming Conventions
- Use **clear, descriptive names** for all identifiers
- Use consistent naming patterns throughout codebase
- Avoid abbreviations unless universally understood
- Follow language-specific conventions (PascalCase, snake_case, etc.)

### Code Organization
- One responsibility per module/class/function
- Logical grouping of related functionality
- Clear separation between public APIs and internal implementation
- Consistent file structure within each layer

### Comments & Documentation
- Document **why**, not **what** (code shows what it does)
- Include comments for non-obvious logic
- Document assumptions and constraints
- Keep comments in sync with code (outdated comments are worse than none)

---

## Integration & Deployment

### Integration Checklist
- ✅ All tests pass (unit, integration, performance)
- ✅ Code follows standards in this document
- ✅ Documentation is complete and accurate
- ✅ Changes are backward compatible OR migration plan documented
- ✅ Performance impact understood and acceptable
- ✅ Security implications reviewed (if applicable)
- ✅ Code reviewed by agent pair (if available)

### Pre-Commit Requirements
- ✅ All tests pass
- ✅ Code passes linting/style checks
- ✅ Documentation updated
- ✅ Commit message is clear and references specs

### Post-Commit Verification
- ✅ CI/CD pipeline passes
- ✅ Integration tests pass in target environment
- ✅ Performance benchmarks pass
- ✅ Staging deployment successful (if applicable)

---

## Agent-Specific Directives

### Grounding Memory
- **Implement grounding memory retrieval logic** for context preservation
- **Reserve context tokens** for grounding memories (don't let them exceed 20% of window)
- **Block agents from modifying immutable memories** (safety constraint)
- Use grounding memories to enforce proprietary rules and constraints

### Execution Model
- Read and follow specifications completely
- Do not deviate from specs without explicit approval
- Flag ambiguities or conflicts immediately
- Verify assumptions with human oversight
- Update specs if implementation reveals gaps

### Context Preservation
- Use files as memory; do not rely on context windows alone
- Update progress documentation after each significant change
- Merge duplicate information while preserving unique insights
- Create backups before major reorganizations

---

## Related Documents

- [END_TO_END_PRODUCT_DEVELOPMENT.md](END_TO_END_PRODUCT_DEVELOPMENT.md) - Development phases with stage-specific coding requirements
- [TANGENT_CAPTURE_PROTOCOL.md](TANGENT_CAPTURE_PROTOCOL.md) - How to capture coding insights and design patterns discovered during development
- [MASTER_PLAN.md](MASTER_PLAN.md) - Strategic objectives and confidentiality guidelines
- [MASTER_PLAN.md](MASTER_PLAN.md#documentation-governance) - Official document registry and governance

---

## Version History

| Date | Status | Change |
|------|--------|--------|
| 2025-12-19 | ✅ CREATED | Consolidated from Coding_Directives.md |
| 2025-12-19 | ✅ LINKED | Integrated with END_TO_END_PRODUCT_DEVELOPMENT.md |

---

**All code produced by HaiberDyn agents must adhere to these standards. No exceptions.**

