<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/AuxiliumUX/Copilot_Instructions.md
PROCESSED: 2026-01-17T16:55:22.864164
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: tools/implementation (1.00), natural_assistant/integration (0.70), video_analysis/documentation (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# GitHub Copilot and Coding Agents Guidelines

← [Back to README](README.md)

This document provides project-specific guidance for GitHub Copilot and AI coding agents working on EveAuxiliumUX.

## 1. Development Environment

- Always use .NET 9.0 as the target framework. Do NOT use .NET 8.0 or lower, even if it is the default installed version.
- Ensure the .NET 9 SDK is installed and active. Use or update a global.json file to enforce SDK version consistency if possible.
- The project uses MudBlazor for UI components. Follow official integration patterns and ensure theming consistency.
- If CI or local tooling defaults to an older .NET version, explicitly install and use .NET 9 before building.

## 2. Project Structure & Patterns

- Organize Blazor components by feature, using folders and clear naming conventions.
- Use the centralized ThemeProvider for styling. Do not hardcode colors or styles in components.
- Ensure all UI is responsive across desktop, tablet, and mobile.

## 3. Coding Standards

- Use meaningful names, modular and maintainable code, avoid duplication.
- Follow Microsoft's C# conventions. Use async/await, prefer explicit types over var unless obvious.
- In Blazor, use parameters for component interaction, document public APIs, handle exceptions gracefully.

## 4. Pull Requests & Commits

- Reference related issues in PRs. Ensure code builds under .NET 9. Provide screenshots or GIFs for UI changes if possible.
- Use concise, descriptive commit messages (e.g., fix: resolve nav drawer bug).

## 5. Testing & Validation

- Manually test UI on desktop and mobile. Add or update unit tests for new features or bug fixes.

## 6. Additional Notes

- Prefer modern, idiomatic Blazor/.NET code. Use official documentation. If unsure, default to best practices or raise a discussion.

---

Thank you for contributing to EveAuxiliumUX! Your efforts help make this project better for the Eve Online community.
