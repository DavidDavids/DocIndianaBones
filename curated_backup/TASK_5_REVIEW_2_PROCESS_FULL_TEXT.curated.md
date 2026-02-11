<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/TASK_5_REVIEW_2_PROCESS_FULL_TEXT.md
PROCESSED: 2026-01-17T04:30:18.516873
NOTE: Original source file may no longer exist at this location.
-->

# PROCESS SECTION - FULL TEXT FROM MASTER_PLAN.md

> **TAGS**: business_vision/implementation (1.00), operations/governance (0.70), logic_flows/integration (0.30)

> **TYPE**: detail

# PROCESS SECTION - FULL TEXT FROM MASTER_PLAN.md

**For User Annotation & Accuracy Validation**

**Instructions:** 
- Read each section below (extracted from MASTER_PLAN.md lines 409-900)
- Annotate directly: 
  - `[KEEP]` = Accurate, leave as-is
  - `[FIX]` = Inaccurate, needs correction (add what correct version should be)
  - `[DELETE]` = Remove this section entirely
  - `[WHY?]` = Unclear, need your explanation
  - `[INACCURACY: ...]` = Mark false/outdated claims
- Save annotations and return for implementation

---

[DELETE: Entire PART 2 - Portfolio concept outdated, not relevant to current focus]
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

[FIX: PART 3 has meat - needs massage/refinement but direction is sound]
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

[KEEP FOR NOW: PART 4 onwards still relevant but too granular for current editing session. Defer detailed review.]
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
- Includes everything below (see PART 4F for detailed template)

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


<!-- BLOCK_SEPARATOR -->

# 6C. Handling Too Much Success (Scaling Plan)

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), security/governance (0.20)

> **TYPE**: detail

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
- [ ] $6000+ revenue
- [ ] Product refined based on feedback

**Week 4-6: Full launch**
- [ ] 30+ customers
- [ ] $15K+ revenue
- [ ] Ready to scale or kill decision made

---

[NOTE: Summary reflects full PART 4+ structure which is deferred. Will need update after PART 3 massage and PART 4 review.]
## SUMMARY: Process Category

**Key Concepts:**
- Portfolio approach: Launch 3 MVPs in parallel, not single product bet
- Infrastructure reuse: Build Discord bot once, use for all 9 products
- Gate-driven: Pass gate before moving to next phase
- Metric-driven: Every decision backed by data
- Kill decisions: Know when to stop if product isn't working
- Scaling plan: Know what happens if too successful
- Launch ready: Complete checklist, operational readiness, testing

**Process Documents to Create (Per Category):**
1. BUSINESS_PORTFOLIO.md - All 9 businesses evaluated and scored
2. PHASE_1_SELECTION.md - Top 3 selected, locked, approved (Gate 2)
3. PRODUCT_SPEC_[1-3].md - Full spec for each selected product (Steps 1-6)
4. TELEMETRY_PLAN.md - What metrics tracked, where, how often
5. LAUNCH_CHECKLIST_[1-3].md - Per-product launch readiness verification

**Current Status:** Awaiting GATE 1 completion (business evaluation)


