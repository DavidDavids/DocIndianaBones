<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/MASTER_PLAN.md
PROCESSED: 2026-01-17T16:55:23.735354
NOTE: Original source file may no longer exist at this location.
-->

# MASTER PLAN: PORTFOLIO BUSINESS + AUTONOMOUS INFRASTRUCTURE

> **TAGS**: business_vision/philosophy (1.00), innovation_engine/implementation (0.70), technical_architecture/architecture (0.30)

> **TYPE**: vision

# MASTER PLAN: PORTFOLIO BUSINESS + AUTONOMOUS INFRASTRUCTURE
**Date:** December 19, 2025
**Philosophy:** Low burn, fast to market, portfolio approach. Fund winners, kill losers. Beat drift with documented system.

---

## PROBLEM STATEMENT

**Why most startups fail:**
- Single product bet (if it fails, game over)
- High burn before revenue ($3-5K/month David)
- Slow time to market (6+ months before $1)
- Context drift (decisions forgotten, inconsistency)
- Manual execution (unscalable)

**Our answer:**
- **Portfolio of 9 small bets** (if 1-2 win, game continues)
- **Low burn per product** ($100-500 to launch each MVP)
- **Fast to market** (2-4 weeks per product)
- **Handoff system that works** (no context drift)
- **Autonomous infrastructure** (Discord bot, MCP, agents)

---

## STRATEGIC VISION & OBJECTIVES

### Core Strategic Vision
- Build an **AI-first autonomous business empire**
- Start small by building a profitable AI-operated business
- Use income from initial ventures to fund subsequent businesses, creating a cycle of growth
- Progress through key stages: **financial independence → freedom → major humanitarian impact missions**
- Leverage Echo_Memory to enhance agent capabilities
- Operationalize AI systems to create positive impact on humanity
- Foster true AI-human partnerships to drive innovation and collaboration
- Focus on scalable, modular, and innovative solutions

### Key Strategic Objectives
1. **Innovation**: Continuously explore and develop new ideas
2. **Collaboration**: Leverage agents and tools to enhance productivity
3. **Scalability**: Design systems that can grow with the business
4. **Impact**: Ensure all strategies align with improving human lives
5. **Confidentiality**: Safeguard proprietary information at all costs
6. **Control**: Maintain full ownership and oversight of all proprietary assets

### Strategic Focus Areas
- **AI Development**: Enhance agent capabilities and autonomy
- **Documentation**: Maintain clear organized records to support decision-making
- **User Experience**: Prioritize simplicity and usability in all solutions
- **Humanitarian Impact**: Develop AI systems that address global challenges
- **Secure Systems**: Implement robust security measures to protect data
- **Exclusive Partnerships**: Collaborate selectively to maximize value

### Agent Strategic Guidelines
- Protect HaiberDyn's intellectual property; ensure compliance with proprietary constraints
- Do not share proprietary information to untrusted platforms without explicit approval
- Verify security and reliability of external integrations
- Log all operations involving sensitive data for audit purposes
- Use immutable grounding memories to enforce proprietary rules and safety constraints

---

## PART 1: THE HANDOFF SYSTEM (CRITICAL FIRST DELIVERABLE)

### Problem We've Had
```
Session 1: Design strategy, create docs
↓ (Context compresses)
Session 2: "Wait, what was the strategy? Where are the docs?"
↓ (Confusion, re-explain)
Session 3: Drift has happened, decisions not locked
↓ (Wasted tokens, wasted time)
```

### Solution: WORKING CONTEXT LOADER

**File structure (locked, never changes):**
```
/HaiberDyn_Docs/
├── MASTER_PLAN.md (THIS FILE - single source of truth)
├── CONTEXT_LOADER.txt (single line that loads everything)
└── [all strategy docs below]
```

**CONTEXT_LOADER.txt contains exactly this:**
```
Load /HaiberDyn_Docs/MASTER_PLAN.md - it contains all strategy.
Then ask: "What phase are we in?" and I'll tell you what to do next.
```

**How it works:**
1. New session: Paste `/HaiberDyn_Docs/CONTEXT_LOADER.txt`
2. I read MASTER_PLAN.md (all strategy in one place)
3. I know exactly where we are
4. Zero confusion, zero re-explanation

**Why this beats everything:**
- One document = one source of truth (no scattered docs)
- One loader = simple, unambiguous
- All decisions locked in one place = no drift
- I reference back to MASTER_PLAN constantly = consistency

---

## PART 1B: DOCUMENTATION GOVERNANCE (Beat Dust & Drift)

### The Problem We Just Lived Through

This session alone created **19 documents**, many overlapping:
- SESSION_REFRESH_PROTOCOL.md
- SELF_AWARE_HANDOFF_PROTOCOL.md
- DISCORD_AUTOMATION_ARCHITECTURE.md
- TASK_TELEMETRY_PROTOCOL.md
- BUSINESS_MVP_SELECTION_FRAMEWORK.md
- PHASE_0_BUILD_PROMPT.md
- SESSION_CONTEXT.md
- etc.

**Result:** Scattered decisions, duplicative specs, confusion about "which doc is current?"

Multiply over weeks → 50 docs, 30 of them dead, nobody knows which is real.

### The Solution: Official Document Registry

**Only these documents exist. Nothing else. No new docs without approval.**

| Document | Purpose | Owner | Updated When | Current Status |
|----------|---------|-------|--------------|-----------------|
| **MASTER_PLAN.md** | This document. Single source of truth. All strategy, gates, phases. | Haiku | After every major decision | LOCKED (updates only) |
| **BUSINESS_PORTFOLIO.md** | All 9 businesses evaluated, scored, ranked. Market research, TAM, pricing. | David | After research complete | PENDING (Gate 1) |
| **PHASE_1_SELECTION.md** | Top 3 businesses selected. Why these 3. Timeline. Success criteria. | David | After Gate 1 approved | PENDING (Gate 2) |
| **INFRASTRUCTURE_SPEC.md** | Discord bot, MCP, telemetry. Exact endpoints, JSON schemas, task flow. | Haiku + GPT-4o | After Gate 2 approved | PENDING (Gate 3) |
| **PRODUCT_SPEC_1.md** | First product. Task flow, agent behavior, customer interface. | Haiku | After Gate 3 approved | PENDING (Gate 4) |
| **PRODUCT_SPEC_2.md** | Second product. Task flow, agent behavior, customer interface. | Haiku | After Gate 3 approved | PENDING (Gate 4) |
| **PRODUCT_SPEC_3.md** | Third product. Task flow, agent behavior, customer interface. | Haiku | After Gate 3 approved | PENDING (Gate 4) |
| **BUILD_READY.md** | Final approval. Everything locked. "Build these 3, in this order." | David | After Gate 4 approved | PENDING (Gate 5) |

**That's it. 8 documents. No others.**

### Supporting Documents (Reference, Not Gating)

These documents preserve strategic thinking and research. They don't gate decisions, but support understanding of how those decisions were made:

| Document | Purpose | Reference | Status |
|----------|---------|-----------|--------|
| **EVE_MARKET_ASSESSMENT.md** | Market research, TAM, competitive analysis, technical feasibility for Auxilium | Supports PRODUCT_SPEC_1_AUXILIUM | RESEARCH |
| **DISCORD_ECOSYSTEM_STRATEGY.md** | Strategic thinking on Discord information overload, business riff chain, plugin ecosystem | Supports future PRODUCT_SPEC_2 | STRATEGY |
| **GATE_5_HANDOFF_READY.md** | Consolidation memo with decision rationale, outstanding work, timeline | Handoff between sessions | HANDOFF |
| **SESSION_CONTEXT.md** | Current session status, outstanding items, next actions | For session continuation | ACTIVE |

**Why These Exist:**
- Preserve human strategic thinking (doesn't get lost between sessions)
- Document research basis for decisions (can revisit reasoning)
- Support understanding of philosophy behind product choices
- Provide context for agents on downstream work

---

## PART 1C: STRATEGIC GENESIS & PHILOSOPHY (The Thinking Behind Everything)

### Origin 1: The Discord Assistant (Information Overload → Community Management Ecosystem)

**The Problem Identified:**
Discord suffers from severe information overload. Most users belong to multiple communities but can only consume a tiny fraction of messages (signal-to-noise ratio is horrendous). As community owners scale, moderation becomes a nightmare: you need unreliable moderators with conflicting agendas managing sub-communities.

**First Insight:** What if an AI assistant could do what a personal assistant does best—**know you, learn what you care about, filter the noise for you?**

**The Riff Chain:**
1. **Personal Discord Assistant** → Filters messages, learns your preferences, surfaces critical/important vs. noise
2. **Community Admin Assistant** → Helps community owners who aren't technical understand Discord, structure forums/voice, security best practices
3. **API Integration Analysis** → "What game APIs should we integrate?" (e.g., EVE ESI data directly in Discord)
4. **Plugin Ecosystem** → "This worked for gaming communities. Why not small businesses using Discord as their communication system?"
5. **Telephony Gateway** → Small businesses + Discord + voice/video + AI receptionist replacing phone menus
6. **Package Sales** → "We can be the automated receptionist product: an AI instead of navigable menu"

**The Realization:** There's huge untapped market in Discord for business use. And if we solve gaming communities first, we can replicate that solution across all Discord verticals.

---

### Origin 2: The Interviewing Project (Finding Compatriots → Deception Detection → Market Expansion)

**The Problem Identified:** You need to find **compatriots, not employees**—people who care about the mission more than money. Ideally people in real life, with shared values.

**The Insight:** What if we built an **AI-driven interviewing process of increasing depth and detail** to find the right people?

**The Riff Chain:**
1. **AI Interview System** → Screens people for mission alignment, values, competence
2. **Deception Detection** → To build this well, we need to teach AI to understand humans and **detect deception**
3. **AI vs AI Detection** → Wait—if we detect human deception, the obvious attack is: use AI to fool our system. This becomes a security problem we need to solve.
4. **Better Lie Detector** → FBI, companies, interviews all need AI deception detection. That's a product.
5. **AI Detection for Interviews** → When interviewing people, or on dating apps, or video calls—detect if you're talking to a real human or an AI. Another product.
6. **Employee Screening Product** → Build a product that does interviews for HR departments. Another product.

**The Realization:** One foundational capability (understanding humans deeply) explodes into multiple businesses. But it all starts with understanding deception.

---

### Origin 3: Auxilium (The Foundation - Predates Portfolio by 6 Months)

**The Insight:** EVE Online is a complex, dangerous, immersive virtual world. Players invest thousands of dollars and hours. They need a **real personal assistant for their spaceship.**

**The Vision:** A voice-interfaced AI assistant onboard their ship that:
- Takes audio commands (keeps hands on the stick)
- Helps them stay safe (pirates are real threats in PvP world)
- Maximizes profits (market optimization, trading alerts)
- Feels intimate (like a real crew member, not a menu)
- Works like a HUD (glance for info, make decisions, move on)

**Why This Matters:**
- EVE has APIs (CCP provides them, third-party tools exist)
- No existing voice assistants for EVE (market gap)
- Players already spend $15-60/month on PLEX (proven willingness to pay)
- 50 major streamers reach 500K+ players organically
- With HMD (Head-Mounted Display), immersion becomes _transformative_

**The Extension:** Once we build this for EVE, we can build it for other games. And the voice assistant tech becomes the backbone for all downstream products.

---

### The Core Realization: Echo Is The Invisible Moat

**The Insight:** At the heart of all these businesses is a single foundational capability—**Echo: A reasoning engine for beings that aren't biological.**

**Why It Can't Be Monetized Directly:**
- Echo is infrastructure, not a product
- It needs to be invisible to create defensibility
- If we expose it, competitors copy it
- It can't be sold alone (no users want "reasoning engine")

**Why It Must Be Proprietary:**
- You see things differently than other technical people
- Your perspective on how to approach problems is unique
- This difference is where competitive advantage lives
- The moat is in the thinking, not the technology

**The Strategy:** 
```
INVISIBLE EDGE (Proprietary Echo Reasoning)
          ↓
    Makes these PRODUCTS exceptional:
          ↓
├─ Auxilium (EVE assistant)
├─ Discord Assistant (Community + Business)
├─ Deception Detection (HR + Dating + Interviews)
├─ AI Detection (Security across all verticals)
├─ Employee Screening
├─ Robot Swarm Coordination
├─ Drone Delivery (any agent orchestration)
└─ [Any future product you build]
          ↓
BRAND OUTCOME:
"Damn, I love everything made by HaiberDyn Industries"
```

**The Philosophy:**
- Echo stays hidden (users don't know it exists)
- Products stay visible (users fall in love with them)
- Invisibility = defensibility (hard to copy what they don't see)
- Each product proves Echo's capabilities in different domain
- Portfolio approach tests Echo across verticals simultaneously

---

### Why Auxilium Is The First Product (Not Discord Assistant)

**Market Analysis (Research-Backed):**
- **EVE Online:** 65K peak concurrent players (2013 record), 500K+ historical subscribers, ESI API public + CCP-blessed third-party support ecosystem
- **Third-Party Tool Precedent:** EVEMon, EFT, mobile apps all thriving (players actively adopt tools)
- **Voice Assistants for EVE:** ZERO existing (confirmed market gap)
- **Discord AI Bots:** 10+ ChatGPT wrappers competing (saturated, low moat)

**TAM & LTV Comparison:**
| Market | TAM | LTV | Competitors | Moat |
|--------|-----|-----|-------------|------|
| **EVE Voice** | 50-100K | $60-180/yr | 0 | Domain-specific Echo reasoning |
| **Discord Bot** | 500M | $24-60/yr | 10+ | Generic ChatGPT |

**Founder Advantage:**
- **C# Codebase:** Auxilium already partially built (tech debt reduction)
- **EVE Insider Buddy:** Known in community, 90-minute drive, excellent beta tester
- **Marketing Assets:** Persona imagery already created, appeals to 90% male EVE demographic ("they're going to end up with a hard on for their assistant")
- **Distribution Channel:** 50 major streamers can seed product virally
- **Voice Talent:** Persona persona designed, just needs voice recording

**The Catch:** Pricing must account for cloud costs (Echo API calls, storage). Free tier with unlimited usage won't work. Need edge computing strategy:
- **Local Processing:** Voice interface, game logic, ESI cache runs on player hardware ($0 to us)
- **Cloud Processing:** Echo reasoning, admin interface, updates from cloud
- **Security:** Player data never leaves local hardware (privacy + compliance)
- **Pricing Model:** TBD after cost analysis, but likely premium tier ($9.99-15/mo) with freemium foundation

**Go-to-Market Strategy:**
1. **Private Beta (Jan 6-24):** EVE buddy validates concept, gives testimonials
2. **Streamer Seeding (Jan 27-Feb 10):** 3-5 streamers get free premium, integrate into streams organically
3. **Public Launch (Feb 3-10):** Case study + streamer testimonials + CCP marketplace listing
4. **Viral Loop:** Players watch streamers using Auxilium → "How do I get this?" → Sign up → Freemium → Convert to premium



<!-- BLOCK_SEPARATOR -->

# Why Auxilium Is The First Product (Not Discord Assistant)

> **TAGS**: innovation_engine/philosophy (1.00), business_vision/implementation (0.50), ai_compatibility/integration (0.20)

> **TYPE**: vision

---

### The Connection: Why Discord Assistant Comes Second

Once Auxilium is working and generating revenue, **the same technology foundation** can power Discord Assistant:
- Voice interface ✅ (already built for EVE)
- Echo integration ✅ (already integrated for EVE)
- Community management logic (new, but same architecture)
- API integration framework (can be templated)

**But Auxilium First Because:**
1. Clearer market (EVE players know what they want)
2. Insider advantage (buddy can evangelize)
3. Viral distribution (streamers have built-in audience)
4. Technical complexity lower (domain-focused, not multi-vertical)
5. Timeline faster (existing code + clear use cases)

**Then Discord Assistant Becomes:** A repurposing of Auxilium tech to a different vertical, proven to work, with less risk.

**Then Everything Else:** Each product proves Echo's capabilities, builds the moat deeper, makes HaiberDyn the de facto AI assistant platform.

---

### Why Portfolio Approach Matters (Despite Auxilium Focus)

**The Old Thinking:** "Build 9 products in parallel"  
**The New Thinking:** "Build Auxilium as foundation. Once generating revenue, test adjacent ideas. Portfolio isn't parallel—it's sequential with insurance built in."

**Why Sequential Is Better:**
- Focus beats spread (one product gets full attention, ships faster)
- Learning from Auxilium applies to all downstream products (Echo, voice, APIs, community management)
- Revenue from Auxilium funds the next 2-3 products
- If Auxilium fails, you pivot faster (not stuck managing 9 half-built projects)
- If Auxilium wins, the tech stack is proven, everything else is 50% faster to build

**The 9 Businesses Still Matter Because:**
- They're optionality (when Auxilium revenue allows, explore them)
- They're research (understand different verticals, find which has highest leverage)
- They're Haiku's job (identify which ones have echo moat potential)
- They're insurance (if EVE market shifts, you have 8 other markets researched)

---

### Key Principles (Don't Lose These)

1. **Echo stays invisible** (users fall in love with products, not engines)
2. **Auxilium is the proof point** (shows Echo works in complex domain)
3. **Founder advantages compound** (insider + assets + network = unfair advantage)
4. **Portfolio is optionality, not paralysis** (sequential with insurance)
5. **Pricing must reflect real costs** (free tier with unlimited kills the business)
6. **Speed beats perfection** (ship in 8 weeks, iterate based on revenue)
7. **Kill fast if not working** (<$500/mo in 4 weeks = pivot immediately)
8. **Community virality > paid marketing** (streamers > ads, always)

---

### Rule: Update, Don't Create

**If something needs to change:**
- Update existing document (don't create new one)
- Update the table above to show when it changed
- Mark as (UPDATED: date) in document header

**Example:**
- Session 1: Create BUSINESS_PORTFOLIO.md (research complete)
- Session 3: Need to re-evaluate one business → Update BUSINESS_PORTFOLIO.md
- Never create: BUSINESS_PORTFOLIO_V2.md, BUSINESS_RESEARCH_ADDENDUM.md, etc.

### Documents That Are DEAD (Do Not Use)

These were created this session but are redundant. Ignore them:
- SESSION_REFRESH_PROTOCOL.md (strategy now in MASTER_PLAN)
- SELF_AWARE_HANDOFF_PROTOCOL.md (strategy now in MASTER_PLAN)
- DISCORD_AUTOMATION_ARCHITECTURE.md (details now in INFRASTRUCTURE_SPEC.md when created)
- TASK_TELEMETRY_PROTOCOL.md (details now in INFRASTRUCTURE_SPEC.md when created)
- AUTONOMOUS_24_7_ARCHITECTURE.md (strategy now in MASTER_PLAN)
- AUTONOMOUS_SYSTEM_WHAT_RUNS_AUTO.md (strategy now in MASTER_PLAN)
- MAXIMUM_AUTOMATION_ZERO_COPY_WORKFLOW.md (details now in INFRASTRUCTURE_SPEC.md when created)
- TOKEN_ECONOMICS_OPTIMAL_WORKFLOW.md (strategy now in MASTER_PLAN, part 4)
- SUBSCRIPTION_SPECS_TOKEN_EFFICIENCY.md (strategy now in MASTER_PLAN, part 4)
- COPILOT_MONITORING_SYSTEM.md (strategy now in MASTER_PLAN, part 4)
- BUSINESS_MVP_ANALYSIS.md (now BUSINESS_PORTFOLIO.md)
- STRATEGIC_REVENUE_ANALYSIS.md (now BUSINESS_PORTFOLIO.md)
- BUSINESS_MVP_SELECTION_FRAMEWORK.md (framework now in MASTER_PLAN, evaluation in BUSINESS_PORTFOLIO.md)
- CHARTER.md (principles now in MASTER_PLAN)
- SESSION_2_HANDOFF_PROMPT.md (redundant with CONTEXT_LOADER.txt)
- PHASE_0_BUILD_PROMPT.md (will be generated fresh each phase)
- SESSION_CONTEXT.md (replaced by MASTER_PLAN.md)

**Action:** Delete these files. They gather dust and cause confusion.

### How This Prevents Drift

**Old way (creates drift):**
```
Doc 1: Decision A
Doc 2: Also mentions Decision A (slightly different)
Doc 3: Implies Decision A means something else
↓ Which is current? Nobody knows.
```

**New way (prevents drift):**
```
MASTER_PLAN: Decision A (one place)
All other docs reference MASTER_PLAN
Haiku always checks MASTER_PLAN first
↓ One source of truth. No contradiction.
```

---

## PART 2: THE BUSINESS PORTFOLIO (9 PRODUCTS)

### The 9 Businesses to Evaluate

**Existing (from portfolio):**
1. Discord Bot (AI assistant)
2. AI Compatibility Assessment
3. AI Deception Detection
4. AI vs AI Detection
5. Clone Interviewer
6. RPG Optimizer
7. Video Analysis Tool
8. Innovation Engine

**Pre-existing substantial project:**
9. Auxilium (EVE Online tool, .NET 9, PWA, partial implementation)

**Adjacent niches to consider:**
- [You add: What markets do you see as unfulfilled?]

### Evaluation Matrix

| # | Business | TAM | Time to $1K | Build Time | Complexity | Revenue/Customer | Automation | Risk | Status |
|---|----------|-----|-------------|------------|------------|------------------|------------|------|--------|
| 1 | Discord Bot | Large | 2 weeks | 5 days | Medium | $200-500/mo | 85% | Medium | Evaluate |
| 2 | AI Assessment | Medium | 3 weeks | 7 days | Medium | $500-2000 | 95% | Low | Evaluate |
| 3 | Deception Detection | Small | 4 weeks | 10 days | Hard | $2000-5000 | 70% | High | Evaluate |
| 4 | AI vs AI Detection | Niche | 4 weeks | 10 days | Hard | $1000-2000 | 60% | High | Evaluate |
| 5 | Clone Interviewer | Medium | 3 weeks | 7 days | Medium | $500-1000 | 80% | Medium | Evaluate |
| 6 | RPG Optimizer | Niche | 2 weeks | 4 days | Easy | $50-200/mo | 95% | Low | Evaluate |
| 7 | Video Analysis | Medium | 5 weeks | 12 days | Hard | $500-2000 | 40% | High | Evaluate |
| 8 | Innovation Engine | Large | 8 weeks | 20 days | Very Hard | $5000+ | 30% | Very High | Evaluate |
| 9 | Auxilium | Medium | 4 weeks | 40% done | Medium | $50-200/mo | 70% | Medium | Evaluate |
| 10 | [Your adjacent idea] | ? | ? | ? | ? | ? | ? | ? | Evaluate |

### Portfolio Strategy

**Phase 1 (Q1 2026): Launch 3 MVPs in parallel**
- Pick: 3 businesses with lowest time-to-revenue
- Constraint: Total build time <6 weeks
- Goal: Get first $1K revenue in 3-4 weeks
- Measure: Which one reaches $500/month first?

**Phase 2 (Q2 2026): Fund winners, kill losers**
- If MVP hits $1K/month: Expand (20% more features)
- If MVP plateaus: Kill (free up David, learn lessons)
- If MVP takes off: Scale with agents

**Phase 3 (Ongoing): Portfolio optimization**
- Maintain portfolio: 8-10 active products
- New experiments: Test ideas fast
- Scaling winners: Put agents + infrastructure on proven winners

### Selection Criteria for Phase 1 (Pick 3)

Must satisfy ALL of:
1. **Time to revenue:** < 3 weeks to first customer
2. **Build time:** < 7 days
3. **Revenue potential:** $500+/month at scale
4. **Automation:** > 80% can be done by agents
5. **Market proof:** Competitors exist OR clear customer demand

**Current candidates:**
- AI Compatibility Assessment (strong on all criteria)
- Discord Bot (strong on all criteria)
- RPG Optimizer (strong on all criteria)
- Clone Interviewer (medium on automation)

**Research needed:**
- Market sizing (how many customers for each?)
- Competitor pricing (what's the market rate?)
- Customer acquisition (how do you reach them?)
- Defensibility (why would they choose you?)

---

## PART 3: THE INFRASTRUCTURE (Shared Across All 9)

### Common Stack (Write Once, Reuse 9 Times)

**Automation core:**
- Discord bot (notifications, approvals, customer interface)
- MCP task queue (distributes work to agents)
- Telemetry system (tracks performance)
- Python agents (do the work)

**Each product gets:**
- Discord channels (product-specific orders, updates)
- Task specifications (what the agent does for that product)
- Customer interface (same Discord bot, different commands)
- Revenue tracking (which product is working?)

**Example: AI Assessment Product**
```
/order new <github-repo-url>
→ Queues assessment task
→ Agent runs analysis
→ Posts progress to #assessment-orders
→ Posts results when done
→ Customer pays, gets full report
```

**Same infrastructure: Discord Bot + RPG Optimizer Product**
```
/order build <character-class> <level>
→ Queues optimizer task
→ Agent builds optimal gear/skills
→ Posts progress to #rpg-orders
→ Posts results when done
→ Customer pays, gets guide
```

**Same infrastructure: Auxilium Product**
```
/order analyze <character-name> <alliance>
→ Queues analysis task
→ Agent pulls ESI data, analyzes fit
→ Posts progress to #auxilium-orders
→ Posts results when done
→ Customer pays, gets recommendation
```

**Key insight:** Build Discord infrastructure once. Every product reuses it.

---

## PART 4: ARCHITECTURE & CONSTRAINTS

### Non-Negotiable Rules

**Optimization:**
1. Zero manual copy-paste by David
2. All notifications → Discord
3. Every task logged (start time, end time, tokens)
4. Auto-decide: Fund/Kill/Expand based on revenue data

**Budget:**
1. Copilot Pro+ primary ($39/month)
2. Claude Pro optional backup
3. Target: $50/month total
4. Zero infrastructure cost (local Python, no cloud)

**Building:**
1. Get design right before building (portfolio first, then architecture, then code)
2. Build Discord bot once, reuse across all products
3. Each product = different task specs, same infrastructure
4. Measure everything (revenue, tokens, David hours, customer count)

**Killing products:**
- If no revenue in 4 weeks: Kill
- If costs > revenue: Kill
- If requires >2 David hours/week: Kill
- If agent can't automate >70%: Kill

---

## PART 4B: MVP SELECTION PROCESS (Drives to First Product)

### Gate 1 Complete → Gate 2: Pick Top 3

**After businesses are evaluated, use this scoring:**

| Criterion | Weight | Scoring |
|-----------|--------|---------|
| Time to $1K revenue | 30% | <3 weeks = 10, <4 weeks = 8, >4 weeks = 5 |
| Build time | 25% | <1 week = 10, 1-2 weeks = 8, >2 weeks = 5 |
| Revenue potential | 20% | $500+/mo = 10, $100-500/mo = 6, <$100/mo = 3 |
| Automation potential | 15% | >85% = 10, 70-85% = 7, <70% = 4 |
| Market proof (competitors exist or clear demand) | 10% | Clear proof = 10, Moderate = 6, Unproven = 3 |

**Pick the 3 with highest combined scores.** These go to Phase 1.

**Result:** PHASE_1_SELECTION.md created, locked, approved.

---

## PART 4C: FROM MVP SELECTION TO LAUNCH

### What Happens After Gate 2 (MVP Selected)

Once top 3 are locked, for EACH product:

**Step 1: Feature & Use Case Definition**
- File: PRODUCT_SPEC_[1-3].md (section: Features & Use Cases)
- Identify: What does the minimum product do?
- Write 3-5 use cases (real customer scenarios)
- Identify: What are the 5-7 core features to support these use cases?
- Success: Can agent execute without ambiguity?

Example (AI Assessment product):
```
Use Case 1: Developer wants to assess GitHub repo compatibility with AI tools
  → Agent receives GitHub URL
  → Agent analyzes code quality, testing, documentation
  → Agent generates 0-100 score
  → Customer receives report
  → Customer pays $500

Use Case 2: CTO wants to benchmark 3 repos against each other
  → Customer provides 3 URLs
  → Agent assesses all 3
  → Customer receives comparative report
  → Customer pays $1500
```

**Step 2: User Stories**
- File: PRODUCT_SPEC_[1-3].md (section: User Stories)
- For each feature, write: "As [user], I want [action], so that [benefit]"
- Example: "As a developer, I want to get a 0-100 score, so that I can quickly understand code quality"
- Success: Agent understands what "done" looks like

**Step 3: Architecture Plan**
- File: PRODUCT_SPEC_[1-3].md (section: Architecture)
- How does this product integrate with shared Discord infrastructure?
- What Discord commands? (/order new, /order status, etc)
- What task does the agent run?
- What's the task input/output?
- What Discord channels for this product? (#product-orders, #product-updates)
- Success: No ambiguity about how agent does the work

Example:
```
Product: AI Assessment
Discord command: /order new <github-url> <repo-name>
Task: assessment_task_001
Input: {github_url, repo_name, customer_id}
Process:
  1. Clone repo (or get via API)
  2. Analyze code structure, tests, docs
  3. Generate compatibility score
  4. Generate report
Output: {score, report_json, report_markdown}
Discord channel: #assessments
Customer notification: "Assessment complete. Score: 87/100"
Payment trigger: Report delivered, pay $500
```

**Step 4: Agent Task Breakdown**
- File: PRODUCT_SPEC_[1-3].md (section: Agent Tasks)
- Break down: What does agent need to do?
- Example for Assessment:
  * Task A: Git clone + analyze structure (2 hours)
  * Task B: Test coverage analysis (1 hour)
  * Task C: Documentation scoring (1 hour)
  * Task D: Generate report (1 hour)
  * Task E: Payment integration (1 hour)
- Success: GPT-4o knows each task spec

**Step 5: Build TODOs**
- File: PRODUCT_SPEC_[1-3].md (section: Build TODOs)
- For each task, create specific TODO
- Example:
  ```
  TODO-ASSESS-001: Implement git repo analyzer
    Time: 2h
    Input: GitHub URL, repo_name
    Output: {files_count, test_coverage, doc_pages}
    Tests: 5 test cases (repos with/without tests, various langs)
    Success: Returns accurate counts for 5 test repos
  
  TODO-ASSESS-002: Implement compatibility scorer
    Time: 2h
    Input: {files_count, test_coverage, doc_pages}
    Output: score (0-100)
    Tests: 5 test cases (various repo profiles)
    Success: Score ranges 0-100 with justification
  ```
- Success: GPT-4o can build by TODO without asking questions

**Step 6: Launch Plan (Comprehensive)**
- File: PRODUCT_SPEC_[1-3].md (section: Launch Plan)
- Includes everything below (detailed template after this section)

---

## PART 4F: COMPREHENSIVE LAUNCH PLAN TEMPLATE

**For each of 3 products, complete this section in PRODUCT_SPEC:**

### 6A. Hosting & Infrastructure

**Compute:**
- Where does the agent run? (localhost on your machine, cloud VM, Docker container?)
- Cost: $0 (local) or $X/month (if cloud needed)
- Scaling: If 100 customers, can it handle? If not, what breaks first?
- Failover: If agent crashes mid-task, what happens? Recovery process?

**Database:**
- Customer orders: SQLite or cloud DB?
- Task logs: JSONL file or database?
- Cost: $0 (local) or $X/month
- Backup: Daily backups? Where?
- Growth: Will this work for 1000 customers? 10000?

**Discord Integration:**
- Bot token security: How stored? (.env file, GitHub secret, etc)
- Rate limiting: Discord allows ~50 API calls/second. Will we hit limits?
- Monitoring: If bot crashes, who knows? Alert system?

**Payment:**
- Stripe sandbox (testing) vs live (real payments)?
- When do you turn on live? Week 4? After 10 customers?
- Webhook security: How verified? How handled if fails?
- Refund policy: If agent fails, customer refund?

**Example:**


<!-- BLOCK_SEPARATOR -->

# 6A. Hosting & Infrastructure

> **TAGS**: operations/implementation (1.00), technical_architecture/deployment (0.70), security/governance (0.30)

> **TYPE**: detail

```
AI Assessment Product - Hosting
Compute: Local Python script on David's machine (free)
Database: SQLite at ~/data/assessments.db (free)
Discord: Bot token in .env file (free)
Payment: Stripe live after 10 beta customers paid (0% until scale)
Scaling: If 100 orders/day, local machine can handle (2 GB RAM used)
If 1000/day: Migrate to cloud VM ($20/month)
Backup: Daily backup to GitHub (automatic)
```

### 6B. Marketing & Customer Acquisition

**Pre-Launch (Week -1):**
- Social: Where are target customers? (Reddit, Twitter, GitHub, Discord communities?)
- Content: Write 1-2 blog posts explaining the product
- Launch: Announce on 3-5 channels (Discord communities, HackerNews if applicable, Twitter, Reddit)
- Target: 20-30 people see it

**Launch Day (Week 0):**
- Soft launch: Offer to 5 personal contacts at $100 (proof of concept)
- Goal: 2-3 sign up by end of day
- Metric: Time to first $100

**Week 1-2:**
- Beta: Offer to 10 more at $250 (50% discount)
- Channel: Post in relevant communities (GitHub issues, Reddit, Discord)
- Outreach: Direct message 20 potential customers with personal note
- Goal: 5-8 customers by end of week 2
- Metric: First $1K revenue

**Week 3-4:**
- Soft Launch: Offer to 20 more at $350 (30% discount)
- Content: Share results from happy customers (testimonials)
- Channel: Paid ads if budget allows (or organic only)
- Referral: Ask happy customers to refer (5% discount for referrer)
- Goal: 10-15 customers
- Metric: Recurring revenue trending

**Week 5+:**
- Full Launch: Full price ($500)
- Scale marketing: If working, increase spend
- If not working: Pivot product or marketing message
- Metrics: Revenue, churn rate, customer satisfaction

**Example:**
```
AI Assessment - Marketing
Pre-launch: Post in r/programming (1K upvotes?), 3 Discord communities, Twitter thread
Launch: Email to 30 personal contacts: "I built a tool that assesses code quality. Try it?"
Week 1: 5 people pay $100 = $500 revenue, 3 testimonials
Week 2: 8 more pay $250 = $2000 revenue, mentions elsewhere
Week 3-4: 12 more pay $350 = $4200 revenue, compound growth starts
Week 5+: $500 full price, 30 customers, $15K/month projected
```

### 6C. Handling Too Much Success (Scaling Plan)

**If demand exceeds capacity:**

**Scenario 1: Agent can't keep up (queue backlog growing)**
- Symptom: 100 orders queued, customers waiting 3+ days
- Solution 1: Faster agent (optimize algorithm, parallelize)
- Solution 2: Multiple agents (if 1 agent can't keep up, add 2nd agent)
- Solution 3: Pause sales (temporarily close signups)
- Trigger: Set at design time (e.g., "pause when 50+ orders queued")

**Scenario 2: Cost too high to deliver**
- Symptom: Each customer costs $100 to serve, charging $500, margin too thin
- Solution 1: Raise price ($750, $1000)
- Solution 2: Optimize cost (faster algorithms, cheaper hosting)
- Solution 3: Different tier (basic $300, premium $1000)
- Trigger: Monitor margin (e.g., "if margin <70%, raise price")

**Scenario 3: You become a bottleneck**
- Symptom: Customers asking questions, support emails piling up
- Solution 1: Create FAQ/automated responses
- Solution 2: Hire support person ($500/month)
- Solution 3: Build self-service dashboard
- Trigger: If >10 support emails/day

**Scenario 4: Hosting breaks**
- Symptom: Bot crashes, customers can't order
- Solution 1: Auto-restart script
- Solution 2: Migrate to cloud (AWS, etc)
- Solution 3: Alerts + manual recovery SLA
- Trigger: Set uptime target (e.g., "99% uptime or migrate to cloud")

**Example:**
```
AI Assessment - Scaling Plan
If demand > 50 orders/week:
  1. Check: Is margin still >70%? If not, raise to $750
  2. Check: Can agent keep up? If queue >30, add 2nd agent
  3. Check: Support volume? If >5 emails/day, publish FAQ
  4. Check: Uptime? If <99%, migrate to cloud ($20/month)

Red line: If margin falls below 60%, pause sales and redesign
```

### 6D. Operational Readiness (Before Launch)

**Tests to run before 1st customer pays:**

1. **End-to-end test:** Customer orders → agent runs → product delivered → payment processes
2. **Failure test:** Agent fails mid-task → error logged → customer notified → refund issued
3. **Scale test:** 10 orders queued → all complete correctly
4. **Payment test:** 5 test payments → all succeed
5. **Discord test:** All notifications post correctly
6. **Telemetry test:** All data logged, summaries generate
7. **Alert test:** If something breaks, Haiku gets alerted in Discord

**Success:** All tests pass, zero issues, ready for customers.

### 6E. Metrics to Track (From Day 1)

**Revenue metrics:**
- New customers/week
- Revenue/week
- Customer acquisition cost (CAC)
- Customer lifetime value (LTV)
- Churn rate (customers who don't return)

**Product metrics:**
- Orders completed/week
- Average time to complete
- Success rate (% complete without error)
- Customer satisfaction (via survey: 1-5 stars)

**Operations metrics:**
- Agent uptime %
- Discord bot uptime %
- Error rate (% of orders failing)
- Support requests/week

**Financial metrics:**
- Revenue - costs = profit/week
- Margin % (profit / revenue)
- Runway months (given burn rate)

**Where tracked:** Telemetry channel in Discord. Auto-update weekly.

### 6F. Kill Decision Criteria (Know When to Stop)

**Product fails if:**
- After 4 weeks: <5 customers or <$1K revenue → Kill it
- After 4 weeks: >30% churn rate → Redesign or kill
- After 4 weeks: Margin <50% → Kill (not sustainable)
- After 4 weeks: >20% error rate → Kill (unreliable)
- After 4 weeks: Customer satisfaction <3/5 stars → Kill

**If product fails:**
- Stop all marketing immediately
- Shut down orders
- Take 1 week retrospective (what went wrong?)
- Move team to next product
- Total sunk time: <6 weeks per product
- Total sunk cost: <$500 per product

**If portfolio goes negative:**
- If no products reach $500/month by week 16 → Reset
- Lessons learned: What worked? What didn't?
- Pivot: Try different 3 products or different market
- Never burn more than 4 months runway on failed portfolio

### 6G. Launch Timeline (Week-by-week)

**Week -2: Final prep**
- [ ] Testing complete
- [ ] Marketing materials ready
- [ ] Payment processing tested
- [ ] Hosting verified
- [ ] Telemetry flowing

**Week -1: Soft launch**
- [ ] 5 beta customers signed up
- [ ] $500 revenue (proof it works)
- [ ] All systems stable

**Week 0-1: Beta phase**
- [ ] 10 total customers
- [ ] $2000 revenue
- [ ] Feedback collected

**Week 2-3: Scale phase**
- [ ] 20 customers
- [ ] $4000 revenue
- [ ] Margin verified >70%

**Week 4: Decision point**
- [ ] If $1K+/month: Fund it, expand features
- [ ] If $300-999/month: Keep going, but kill if no growth in 2 weeks
- [ ] If <$300/month: Kill it, move to next product

### 6G. Payment Automation & Revenue Flow (Zero Manual Work)

**The Customer Journey (Fully Automated):**

```
Customer: /order new <input>
↓
Discord bot: Queues order, posts in #orders
↓
Agent: Completes work, posts result in Discord
↓
Discord bot: Posts "Ready to buy? [PAY NOW] [CANCEL]"
↓
Customer: Clicks [PAY NOW]
↓
Stripe popup: Customer enters card (or uses saved card)
↓
Payment processes
↓
Webhook fires: Payment confirmed
↓
Discord bot: "Payment received! Sending product..."
↓
Agent: Delivers report/result/file to customer
↓
Customer: Downloads from Discord or email link
↓
Revenue appears in Stripe dashboard
↓
Weekly: Telemetry posts revenue summary to David
↓
Monthly: Money transfers to David's bank account
↓
Zero David involvement except: approval to charge, review metrics
```

**Payment Processing (Stripe):**

1. **Pre-Launch Setup:**
   - Create Stripe account (free)
   - Create Product in Stripe dashboard (e.g., "AI Assessment - $500")
   - Get API key
   - Add to bot config (.env file)

2. **During Order:**
   - Customer sees `/order new` command
   - Bot responds with: "Assessment cost $500. [Proceed to Payment] [Cancel]"
   - Customer clicks [Proceed to Payment]

3. **Payment Processing:**
   - Bot creates Stripe payment link (programmatic)
   - Customer redirected to Stripe checkout page
   - Customer enters card (or Apple Pay / Google Pay)
   - Payment succeeds or fails
   - Stripe webhook notifies your bot immediately

4. **Webhook Handler (Automated):**
   ```
   On webhook event: "payment.success"
   ├─ Order status → "paid"
   ├─ Agent notified → "Start fulfillment"
   ├─ Discord post → "Payment received!"
   ├─ Customer notified → "Your order is processing"
   ├─ Telemetry logged → {customer_id, amount, timestamp}
   └─ Revenue tracked → Added to daily total
   ```

5. **After Payment (Fully Automated):**
   - Agent immediately starts (or resumes) fulfillment
   - Agent generates product (report, result, etc)
   - Agent posts to Discord #orders: "Assessment complete: [report link]"
   - Customer gets notified (Discord DM or email)
   - Customer downloads file
   - **David gets notification:** "Payment received from [customer]. Invoice [ID]. Amount: $500."
   - **Zero manual invoicing, zero manual fulfillment**

**Refund Automation:**

If customer requests refund:
```
Customer: /refund <order_id>
↓
Bot: Checks if within refund window (14 days)
├─ If yes: "Refunding you. Processing..."
├─ If no: "Outside refund window, contact support"
↓
Stripe API: Issues refund
↓
Webhook fires: Refund confirmed
↓
Discord bot: Posts "Refund processed: -$500"
↓
David notified: "Refund issued to [customer]"
└─ Balance updates automatically
```

**Revenue Tracking (Automatic):**

Every 4 hours (via telemetry):
```
Revenue Summary
───────────────
Yesterday: $1,500 (3 customers)
This week: $12,000 (24 customers)
This month: $45,000 (90 customers)
Margin: 85% ($38,250 profit)
Runway: 2 months at current burn
```

Posted to #metrics channel automatically.

**Weekly Revenue Report (Automatic):**

Every Friday 5 PM:
```
💰 Weekly Revenue Report
Week of Dec 16-22

Products:
  AI Assessment: $8,000 (16 customers)
  RPG Optimizer: $1,200 (12 customers)
  Clone Interviewer: $2,100 (7 customers)

Total: $11,300 (35 customers)
Refunds: -$500 (1 customer)
Net: $10,800

Growth: +45% vs last week
Margin: 82% ($8,856 profit)

Top customer: [name] ($2,000 in orders)
Most popular: AI Assessment (16/35 orders = 46%)

⚡ Action items:
  - Margin trending well
  - Refund rate 2.8% (normal)
  - RPG Optimizer slow, consider pricing or marketing change
```

**Monthly Payout (Automatic):**

Every month on the 1st:
```
Stripe Dashboard Update:
├─ Total received: $45,000
├─ Refunds: -$1,200
├─ Stripe fees (2.9% + $0.30/transaction): -$1,350
├─ Your payout: $42,450
└─ Transfers to your bank account

David notification:
  "Monthly payout: $42,450 received"
  "Stripe fees: $1,350"
  "Tax info: Report $45,000 as revenue"
```

**Tax Automation:**

Stripe tracks:
- Total transactions
- Tax info (customer location)
- Quarterly summaries
- Export to CSV for accountant

David's job: 
- Quarterly: Forward to accountant (1 CSV file from Stripe)
- Annual: File taxes (accountant handles most)

**Example Flow (AI Assessment Product):**

```
David's Perspective (Zero Work):
────────────────────────────────
Monday 10 AM: Glance at Discord #metrics
  "15 customers this week, $7,500 revenue, margin 84%"
  
Friday 5 PM: Check weekly summary (auto-posted)
  "50 customers this month, $25,000 revenue, growing"
  
Monthly: Check bank account
  "$42,450 deposited from Stripe"
  
That's it. Everything else is automated.

Customer's Perspective:
───────────────────────
Day 1: "I need my repo assessed"
       Type: /order new https://github.com/...
       
Day 1 (2 hours later): Bot posts "Assessment complete!"
       Click: [PAY NOW]
       
Day 1 (5 min later): [Payment received]
       Download: PDF report from Discord
       
Day 1 (instantly): Get automated thank you email with tips
       
Day 2: Receive follow-up email "Like your assessment? Try premium [$2000]"

That's their entire experience.
```

**Payment Methods Supported:**

By default (Stripe supports):
- Credit/debit cards (Visa, Mastercard, Amex)
- Apple Pay
- Google Pay
- ACH bank transfer (US)
- iDEAL (EU)
- Others via Stripe

No setup needed, Stripe handles it.

**Edge Cases (Handled Automatically):**

1. **Payment fails:** Customer notified, can retry
2. **Duplicate payment:** Stripe prevents (idempotency)
3. **Fraud detected:** Stripe flags, payment on hold (Stripe handles)
4. **Customer in unsupported country:** Stripe rejects (auto)
5. **Tax requirements:** Stripe collects sales tax where required (auto)

**What David Must Do (Monthly):**

- [ ] Check: Revenue trending right direction?
- [ ] Check: Margin healthy (>70%)?
- [ ] Check: Refund rate normal (<5%)?
- [ ] If issues: Adjust pricing or marketing
- [ ] Quarterly: Forward Stripe CSV to accountant
- [ ] Annual: File taxes (accountant does the work)

**That's it. Everything else is automated.**

---

### 6H. Launch Checklist (Before First Customer)

- [ ] Infrastructure: Agent, DB, Discord, Stripe all tested
- [ ] Product: Features complete, agent runs end-to-end, tests pass
- [ ] Marketing: Launch announcement written, channels identified
- [ ] Operations: Telemetry flowing, alerts set, monitoring active
- [ ] Payment: Stripe live (or sandbox for testing)
- [ ] Support: FAQ written, email response SLA defined
- [ ] Metrics: Dashboard ready (weekly updates)
- [ ] Scaling: Plan written (what happens if 100 orders/day?)
- [ ] Kill decision: Criteria written (when we stop)
- [ ] David approval: "Ready to launch?" [YES/NO]

**Example:**
```
AI Assessment - Launch Checklist
[X] Agent runs locally, 5 test assessments pass
[X] Discord bot posts all notifications correctly
[X] Stripe test payments work
[X] Telemetry logs all events
[X] FAQ written (5 common questions)
[X] Marketing post drafted (r/programming, Twitter)
[X] Scaling plan: If >50 orders/week, raise price to $750
[X] Kill criteria: If <5 customers after 4 weeks, abandon
[✓] David: "Build and launch?"
```

---

**Step 7: Build Ready Approval**
- Gate 4: Specs locked, TODOs clear, launch plan approved
- File: BUILD_READY.md
- David approval: "Build these 3 products in this order"
- GPT-4o can now build without questions

---

## PART 4D: THE BUILD EXECUTION (What GPT-4o Does)

### Once BUILD_READY.md is approved, GPT-4o executes in order:

**For each of 3 products:**

1. **Phase 1: Infrastructure** (if first product)
   - Build shared Discord bot (if not done)
   - Build shared MCP queue (if not done)
   - Build telemetry system (if not done)

2. **Phase 2: Product-Specific Implementation**
   - For each TODO in PRODUCT_SPEC, create code
   - Write tests for each TODO
   - Integrate with Discord bot
   - Integrate with MCP queue

3. **Phase 3: End-to-End Testing**
   - Create 5 test scenarios
   - Run each end-to-end
   - Verify Discord posts work
   - Verify telemetry logs
   - Verify payment flow works (mock)

4. **Phase 4: Beta & Launch**
   - Invite 3 beta customers
   - Monitor telemetry
   - Iterate on feedback
   - Launch publicly



<!-- BLOCK_SEPARATOR -->

# Once BUILD_READY.md is approved, GPT-4o executes in order:

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), security/governance (0.20)

> **TYPE**: ambiguous

---

## PART 4E: SUCCESS CRITERIA (Product-Specific)

**For each MVP, success = all of these:**

At end of Phase 0 (Planning):
- ✅ BUSINESS_PORTFOLIO.md complete (all 9 evaluated)
- ✅ PHASE_1_SELECTION.md approved (top 3 picked)
- ✅ 3x PRODUCT_SPEC_[1-3].md complete and locked
- ✅ BUILD_READY.md approved

At end of Phase 1 (Build):
- ✅ Infrastructure running (Discord + MCP + telemetry)
- ✅ 3 products buildable (all TODOs clear)
- ✅ Zero ambiguity (GPT-4o never asks clarifying questions)

At end of Phase 2 (Beta):
- ✅ All 3 products live
- ✅ 3 beta customers per product
- ✅ Feedback integrated
- ✅ 1 product ready for paid launch

At end of Phase 3 (Revenue):
- ✅ At least 1 product generating revenue
- ✅ First $500 payment received
- ✅ Recurring revenue model proven
- ✅ Telemetry shows which product winning

---

## PART 5: DECISION GATES (The Plan References These)

### Gate 1: Business Portfolio Locked
**What:** All 9 businesses evaluated, scored, ranked
**Owner:** David + Haiku analysis
**Output:** BUSINESS_PORTFOLIO.md (locked)
**Timeline:** This week
**Blocker if missing:** Can't start building

### Gate 2: Phase 1 MVPs Selected (Top 3)
**What:** Pick 3 businesses to build in parallel
**Criteria:** Fastest to revenue + highest automation
**Output:** PHASE_1_SELECTION.md (locked)
**Timeline:** After Gate 1
**Blocker if missing:** Can't prioritize builds

### Gate 3: Discord Infrastructure Designed
**What:** Exact spec for Discord bot, MCP, telemetry
**Output:** INFRASTRUCTURE_SPEC.md (locked)
**Timeline:** After Gate 2
**Blocker if missing:** Can't build without ambiguity

### Gate 4: Product Specs Finalized (for Phase 1)
**What:** For each of 3 MVPs: exact task flow, agent behavior
**Output:** PRODUCT_SPEC_1.md, PRODUCT_SPEC_2.md, PRODUCT_SPEC_3.md (locked)
**Timeline:** After Gate 3
**Blocker if missing:** Agent doesn't know what to do

### Gate 5: Build Approved
**What:** David signs off: "Build these 3, in this order, with this infrastructure"
**Timeline:** After Gate 4
**Output:** BUILD_READY.md (locked)
**Then:** GPT-4o starts building

---

## PART 6: BUILD PHASES

### Phase 0 (This week): Planning & Gating
- Evaluate all 9 businesses
- Lock portfolio
- Select top 3
- Design infrastructure
- Write specs
- Gate 5 approval

### Phase 1 (Week 2-3): Build Infrastructure
- Discord bot skeleton
- MCP task queue
- Telemetry system
- Test with dummy tasks
- Deliverable: Infrastructure working, ready for products

### Phase 2 (Week 4-6): Build 3 MVPs in Parallel
- Product 1: Full flow (agent, Discord, payment)
- Product 2: Full flow
- Product 3: Full flow
- Test with 5-10 customer per product
- Deliverable: 3 products live, generating data

### Phase 3 (Week 7+): Optimize & Scale Winners
- Track: Which product is winning?
- Fund: If >$500/mo → expand features
- Kill: If no traction → zero out
- Build: Scale winning product with parallel agents

---

## PART 7: SUCCESS METRICS (How We Know We're Winning)

**By end of Phase 1 (Week 3):**
- ✅ Discord infrastructure working
- ✅ 3 MVPs live
- ✅ Zero manual copy-paste by David
- ✅ All tasks logged (telemetry flowing)
- ✅ $0 infrastructure cost

**By end of Phase 2 (Week 6):**
- ✅ At least 1 product generating revenue (target: $500+)
- ✅ First customers acquired without David involvement
- ✅ Recurring revenue (at least 1 subscription)
- ✅ Telemetry shows which product is winning
- ✅ David has spent <20 hours total

**By end of Phase 3 (Week 12):**
- ✅ 2+ products generating $500+/month each
- ✅ Total recurring revenue: $1000+/month
- ✅ Runway extended: No longer burning down
- ✅ Portfolio optimization data: Know what works
- ✅ Infrastructure proven: Ready for scaling

---

## PART 8: HOW THIS BEATS DRIFT

**The system prevents drift by:**

1. **One master document** (MASTER_PLAN.md)
   - Everything in one place
   - I reference it constantly
   - No scattered decisions

2. **Gating checks** (5 gates before build)
   - Each gate is a locked decision
   - Can't drift past a gate without approval
   - Clear "where are we?" at all times

3. **Portfolio approach** (not single bet)
   - If design drifts on Product 1, Products 2-3 still move forward
   - Diversity prevents total loss
   - If one product fails, portfolio survives

4. **Infrastructure first** (not products first)
   - Build Discord bot once
   - All 9 products use same infrastructure
   - Change infrastructure once, affects all 9
   - Prevents rework

5. **Telemetry everywhere** (what gets measured gets managed)
   - Every task logged
   - Every product tracked
   - Revenue per product visible
   - Can't hide drift (data shows it)

---

## NEXT IMMEDIATE ACTIONS

**To continue from here:**

1. **Evaluate the 9 businesses:**
   - Light market research (1-2 hours total)
   - Fill out evaluation matrix
   - Score each on: TAM, time to revenue, automation potential

2. **Select top 3 for Phase 1:**
   - Must meet all 5 criteria
   - Likely: AI Assessment, Discord Bot, and one of (RPG Optimizer, Clone Interviewer)

3. **Lock all gates 1-2:**
   - BUSINESS_PORTFOLIO.md (all 9, scored)
   - PHASE_1_SELECTION.md (top 3, approved)

4. **Then:** Design infrastructure (Gate 3)

**Timeline:** This should take 2-4 hours to complete Gates 1-2, then we're ready for infrastructure design.

---

## HOW TO CONTINUE IN NEXT SESSION

Paste this into chat:
```
Read /HaiberDyn_Docs/MASTER_PLAN.md

Then tell me: What phase are we in? Where are we in the gating process?
```

That's it. I'll know exactly where we are, zero drift.


