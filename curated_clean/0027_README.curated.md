<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/Auxilium-Eve.Online/docs/onboarding/README.md
PROCESSED: 2026-01-17T16:55:22.822088
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.40), security/governance (0.30)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# Onboarding Documentation

This section contains guides and resources for onboarding new team members to the Auxilium-Eve.Online project, which follows Domain Driven Design (DDD) principles and leverages GitHub Copilot for efficient development workflows.

## Development Approach

### Domain Driven Design (DDD)
Our architecture is organized into six core domains that align with business capabilities:
- **Auth Domain**: Authentication and authorization
- **EVE ESI Integration Domain**: External API integration
- **User Profile Domain**: User-specific data and personalization
- **Value-Added Domain**: Core business logic and analytics
- **Administration/Moderation API Domain**: Admin and moderation tools
- **Data Access Layer**: Repository pattern over caching infrastructure

See [Architecture Overview](../architecture/Architecture_Overview.md#domain-driven-design--api-domains) for detailed domain specifications.

### Copilot-Driven Workflow
We utilize GitHub Copilot to enable **20-minute issues and PRs** through:
- **Context-Aware Development**: Copilot understands our domain boundaries and patterns
- **Rapid Prototyping**: Quick implementation of domain-specific features
- **Consistent Code Quality**: Copilot suggestions aligned with our architectural patterns
- **Efficient Code Review**: Faster reviews through predictable, pattern-based code

## Finding and Following the Domain Plan

### For Contributors
1. **Identify the Domain**: Determine which domain your work affects using the [API Domain Guide](../api/README.md#api-domains)
2. **Check Domain Boundaries**: Ensure your changes respect domain boundaries and communication patterns
3. **Follow Domain Patterns**: Use established patterns within each domain (see domain-specific documentation)
4. **Leverage Copilot**: Use the [Copilot Instructions](Copilot_Instructions.md) for domain-aware development

### For Work Assignment
- **Issue Labeling**: Tag issues with appropriate domain labels (`domain:auth`, `domain:esi`, etc.)
- **Milestone Planning**: Align work with domain release milestones (see [API Release Plan](../api/README.md#api-domains))
- **Cross-Domain Coordination**: Plan integration points between domains early
- **Copilot Context**: Provide domain context in issue descriptions for Copilot effectiveness

## Contents

### Development Tools and Guidelines

#### [🤖 Copilot Instructions](Copilot_Instructions.md)
Comprehensive guide for using GitHub Copilot effectively in the Auxilium-Eve.Online project:
- Project-specific context and domain knowledge for Eve Online development
- Effective prompting strategies and code quality guidelines
- Common use cases including API endpoint implementation and database queries
- Best practices for security, performance, and Eve Online ESI compliance
- Troubleshooting and advanced techniques for optimal Copilot usage
- Integration with development workflow and code review processes

### Setup and Configuration
- [ ] New Developer Setup Guide
- [ ] Development Environment Configuration
- [ ] Team Processes and Workflows
- [ ] Code Review Guidelines
- [ ] Communication Channels and Tools
- [ ] Project Overview and Context

*Additional documentation coming soon...*
