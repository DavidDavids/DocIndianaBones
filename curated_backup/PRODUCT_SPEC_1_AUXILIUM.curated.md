<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/PRODUCT_SPEC_1_AUXILIUM.md
PROCESSED: 2026-01-17T04:30:18.472647
NOTE: Original source file may no longer exist at this location.
-->

# PRODUCT_SPEC_1: AUXILIUM (EVE Online Voice Assistant)

> **TAGS**: tools/implementation (1.00), ai_compatibility/requirements (0.50), technical_architecture/integration (0.30)

> **TYPE**: detail

# PRODUCT_SPEC_1: AUXILIUM (EVE Online Voice Assistant)

**Status:** LOCKED ✅  
**Date:** December 19, 2025  
**Owner:** David (HaiberDyn)  
**Updated:** (None yet - first version)

---

## **EXECUTIVE SUMMARY**

**Product Name:** Auxilium  
**Target Market:** EVE Online players (50K-100K addressable market)  
**Core Value:** Voice-activated AI assistant for real-time gameplay support, market intelligence, and fleet coordination  
**Revenue Model:** Free tier (5 queries/day) + Premium ($9.99/mo unlimited)  
**Go-to-Market:** Private beta → Streamer seeding → Public launch (8 weeks)

---

## **PART 1: FEATURES & USE CASES**

### **Use Case 1: Combat Support**
**Who:** PvP player in engagement  
**What:** "Auxilium, analyze this threat"  
→ Assistant pulls opponent ship stats (ESI), assesses combat risk, recommends defensive actions  
→ Delivers callout via voice + Discord

**Example Flow:**
```
Player: "Auxilium, analyze target Rifter at 50km"
↓
Agent queries: ESI (ship type, likely fits), player skill data
↓
Echo reasoning: Risk assessment, counter-suggestions
↓
Auxilium: "Rifter vs your Drake: Favored. Kite at 30km, warp if neut present."
↓
Player gets decision support in real-time during combat
```

**Success:** Provides 10+ seconds of decision time advantage in combat

---

### **Use Case 2: Market Intelligence**
**Who:** Trader tracking profits  
**What:** "Auxilium, track Tritanium prices"  
→ Assistant sets alert for buy/sell prices  
→ Delivers notifications when thresholds hit

**Example Flow:**
```
Player: "Alert if Tritanium drops below 4.50"
↓
Agent sets watch: ESI market tracking + Discord notification
↓
[Market moves: Tritanium hits 4.49 ISK]
↓
Discord notification: "Tritanium hit 4.49! Buy signal!"
↓
Player executes trade with timing advantage
```

**Success:** Player saves time scanning market; captures profitable trades

---

### **Use Case 3: Navigation Planning**
**Who:** Ratter planning route through null-sec  
**What:** "Auxilium, safest route to Fountain"  
→ Assistant calculates security scores, checks player killboard data  
→ Recommends route with lowest risk

**Example Flow:**
```
Player: "Route to FOUNTAIN01 station"
↓
Agent queries: ESI gate data, player kill history in regions
↓
Echo reasoning: Risk scoring, alternative routes
↓
Auxilium: "Primary: YZ→X→ABC (green). Backup: QW→R→ABC (yellow). Avoid DEF (red - 20 kills this week)."
↓
Player takes safest route with confidence
```

**Success:** Reduces deaths in transit; saves risk assessment time

---

### **Use Case 4: Fleet Coordination**
**Who:** FC (Fleet Commander) in large battle  
**What:** Voice commands to Auxilium for real-time intel sharing  
→ Auxilium processes commands, posts fleet intel to Discord  
→ All pilots see updated target priorities, enemy composition, defensive recommendations

**Example Flow:**
```
FC: "Auxilium, report enemy capitals"
↓
Agent: Queries ESI for enemy fleet composition, aggregates Discord reports
↓
Auxilium posts to #fleet-intel: "5 Dreads, 10 Carriers, 30 Logi. Recommendation: Focus Dreads."
↓
All fleet pilots get real-time tactical summary
```

**Success:** Improves fleet coordination; reduces comms overhead for FC

---

### **Core Features Identified**

1. **Voice Command Interface** - Player speaks, Auxilium responds
2. **ESI Integration** - Access to EVE market, ship, player, kill data
3. **Discord Integration** - Notifications, alerts, fleet intel posts
4. **Game Logic Engine** - Combat risk scoring, market optimization, navigation planning
5. **Echo Reasoning** - Domain-specific decision support (leveraging Echo's invisible reasoning)
6. **Caching/Performance** - Local cache for frequently-accessed data (reduce API calls)

---

## **PART 2: USER STORIES**

**As a PvP pilot, I want real-time combat risk assessment, so that I can make informed engagement decisions.**
- Success: Auxilium returns risk score + counter suggestions <2 seconds

**As a trader, I want price alerts for tracked items, so that I can execute trades at optimal times.**
- Success: Alert delivers notification within 10 seconds of price threshold

**As a null-sec pilot, I want safe route planning, so that I reduce risk of being killed in transit.**
- Success: Route includes security scoring + alternative options

**As an FC, I want rapid fleet composition analysis, so that I can coordinate fast tactical responses.**
- Success: Intel post appears in Discord <5 seconds after voice command

**As a casual player, I want to learn game mechanics from Auxilium suggestions, so that I improve gameplay.**
- Success: Auxilium provides explanations (not just commands) when asked "why?"

---

## **PART 3: ARCHITECTURE & INTEGRATION**

### **System Architecture**

```
Player (Discord + Voice)
    ↓
Auxilium Voice Interface (Local)
    ├─→ Speech-to-Text (Local)
    ├─→ Game Logic (Local cache)
    ├─→ ESI Client (Local + Cloud)
    ├─→ Echo Integration (Cloud reasoning)
    └─→ Text-to-Speech (Local)
         ↓
    Discord Bot (Cloud or Local)
         ├─→ Notifications
         ├─→ Fleet intel posts
         └─→ Alert delivery
```

### **Discord Integration Points**

**Commands:**
```
/auxilium analyze <target>     → Combat risk assessment
/auxilium route <destination>  → Navigation planning
/auxilium alert <item> <price> → Price tracking
/auxilium market <item>        → Current price + trend
/auxilium fleet <action>       → Fleet intel posting
```

**Channels:**
```
#auxilium-commands    → Player voice commands (logs)
#auxilium-alerts      → Price alerts, trade opportunities
#fleet-intel          → Fleet composition, tactical recommendations
#auxiliary-errors     → Error reporting (if Auxilium fails)
```

**Notifications:**
```
DM to player: "Price alert hit for Tritanium"
DM to player: "Navigation warning: Avoid Region X (10 kills this hour)"
Guild/Alliance channel post: "[Fleet Intel] Enemy fleet: 5 Dreads, 10 Carriers"
```

### **Data Flow**

**1. Voice Command:**
```
Player voice → STT (Speech-to-Text) → Intent parsing → Dispatch to appropriate handler
```

**2. Combat Risk Assessment:**
```
Target name → ESI query (ship type, skills) → Game logic (risk scoring) 
→ Echo reasoning (counter-strategy) → TTS response → Discord post
```

**3. Market Alert:**
```
Set alert (item + price) → ESI polling (every 60s) → Threshold hit? 
→ Discord notification → TTS alert (if voice enabled)
```

**4. Fleet Intel:**
```
FC voice command → Parse targets from Discord/voice → Query ESI + fleet data 
→ Echo reasoning (composition analysis) → Discord post (formatted table) → TTS summary
```

---

## **PART 4: AGENT TASK BREAKDOWN**

### **Task Group A: ESI Integration (Local Client)**

**TASK A1: ESI API Wrapper**
- **Input:** GitHub URL (ESI docs), current C# implementation
- **Output:** Python aiohttp-based async ESI client
- **Time Estimate:** 8 hours
- **Success:** Can query ESI without errors for 100+ consecutive calls
- **Tests:** Unit tests for character data, market data, ship type queries

**TASK A2: Response Caching**
- **Input:** List of frequently-queried endpoints
- **Output:** SQLite cache layer (refresh every 5-60min depending on data freshness needs)
- **Time Estimate:** 4 hours
- **Success:** Cache reduces redundant API calls by 80%+
- **Tests:** Cache hit rate metrics; correctness of stale vs. fresh data

**TASK A3: Error Handling & Retry Logic**
- **Input:** ESI rate limits, API failure modes
- **Output:** Automatic retry + backoff logic
- **Time Estimate:** 3 hours
- **Success:** Zero API call failures that could've been auto-recovered
- **Tests:** Simulate rate limit, verify graceful degradation

---

### **Task Group B: Game Logic (Core Engine)**

**TASK B1: Combat Risk Scorer**
- **Input:** Attacking ship stats, defender stats, engagement distance, player skills (from ESI)
- **Output:** Risk score (0-100) + tactical recommendations (range, tank focus, retreat signals)
- **Time Estimate:** 6 hours (extract from C# logic)
- **Success:** Risk scores match expert player intuition (validate with EVE buddy)
- **Tests:** 10 test combat scenarios with expected outputs

**TASK B2: Market Optimizer**
- **Input:** Item name, current price, buy/sell volume, player ISK budget
- **Output:** Buy/sell recommendations + profit projections
- **Time Estimate:** 4 hours
- **Success:** Recommendations beat random trading by 10%+ ROI
- **Tests:** Historical price data scenarios

**TASK B3: Navigation Risk Calculator**
- **Input:** Start system, destination, current security status
- **Output:** Recommended routes (1-3 options) with security scores + kill data
- **Time Estimate:** 5 hours
- **Success:** Recommended routes avoid 95%+ of dangerous regions
- **Tests:** Known high-risk regions should be flagged; safe routes verified

**TASK B4: Fleet Composition Analyzer**
- **Input:** List of ships (from voice command or Discord parsing)
- **Output:** Fleet strength assessment, engagement recommendations, vulnerability analysis
- **Time Estimate:** 4 hours
- **Success:** Analysis matches FC experience (validate with EVE buddy + streamers)
- **Tests:** 10 historical fleet scenarios with expected outputs

---

### **Task Group C: Voice Interface (TTS/STT + Discord)**

**TASK C1: Speech-to-Text (STT)**
- **Input:** Player voice input via Discord or local mic
- **Output:** Text command (parsed intent)
- **Time Estimate:** 6 hours (integration with SpeechRecognition or Azure)
- **Success:** >90% accuracy on gaming commands (accents, gaming terminology)
- **Tests:** 50 test voice samples across different player accents/quality

**TASK C2: Text-to-Speech (TTS) + Voice Persona**
- **Input:** Text responses from game logic + Echo reasoning
- **Output:** Voice callout (MP3 or direct audio stream)
- **Time Estimate:** 4 hours (integrate pyttsx3 or Azure)
- **Success:** Voice is professional, clear, EVE-appropriate (gaming culture fit)
- **Tests:** 20 representative callout phrases; player poll on voice quality (pass: 4/5+ stars)

**TASK C3: Discord Bot Integration**
- **Input:** Player voice commands via Discord voice channels
- **Output:** Command dispatch, response posting, notifications
- **Time Estimate:** 8 hours
- **Success:** All Discord commands work without errors; latency <2 seconds
- **Tests:** Full end-to-end test (voice command → Discord response)

**TASK C4: Callout Response Generation**
- **Input:** Game logic results + Echo reasoning
- **Output:** Natural language callouts (e.g., "Rifter vs your Drake: Favored. Kite at 30km")
- **Time Estimate:** 6 hours
- **Success:** Callouts are accurate, concise, EVE-vernacular appropriate
- **Tests:** Compare generated callouts to expected for 20 scenarios

---

### **Task Group D: Echo Integration (Reasoning Layer)**

**TASK D1: Echo API Client**
- **Input:** Echo API specification + authentication
- **Output:** Python client for Echo reasoning calls
- **Time Estimate:** 4 hours
- **Success:** Can send queries to Echo and receive structured responses
- **Tests:** Mock Echo responses; verify request/response format

**TASK D2: Prompt Engineering (Domain-Specific)**
- **Input:** Game logic context (combat data, market data, fleet composition)
- **Output:** Prompts that get Echo to provide EVE-appropriate reasoning
- **Time Estimate:** 8 hours (iterative refinement with EVE buddy)
- **Success:** Echo responses are useful, accurate, improve on base game logic alone
- **Tests:** Compare Echo + game logic vs. game logic alone on 10 scenarios

**TASK D3: Response Parsing & Error Handling**
- **Input:** Echo JSON responses
- **Output:** Structured data (scores, recommendations, explanations)
- **Time Estimate:** 3 hours
- **Success:** Parse all valid Echo responses without data loss
- **Tests:** 10 representative Echo response formats

---

### **Task Group E: Edge Computing (Local Runtime)**

**TASK E1: Local Server Setup (Flask/FastAPI)**
- **Input:** Edge compute architecture spec
- **Output:** Local HTTP server for TTS/STT + game logic (Echo calls still hit cloud)
- **Time Estimate:** 6 hours
- **Success:** Server handles 10+ concurrent player commands without slowdown
- **Tests:** Load testing; verify localhost-only access

**TASK E2: Auth & Encryption (Player Data)**
- **Input:** Security requirements (protect ESI tokens, player data)
- **Output:** Local encryption at rest + TLS for cloud comms
- **Time Estimate:** 6 hours
- **Success:** Zero player data exposed in local files or logs
- **Tests:** Security audit; verify encryption working

**TASK E3: Update Distribution**
- **Input:** Edge compute admin interface spec
- **Output:** Mechanism for Echo cloud to push updates to edge instances
- **Time Estimate:** 8 hours
- **Success:** Updates deploy smoothly; rollback works if bad update
- **Tests:** Deploy 5 updates; verify rollback on error

---

## **PART 5: BUILD TODOS (Developer Checklist)**

### **Category: Core Infrastructure**

```
TODO-AUX-001: Project structure + dependencies
  Time: 2h
  Input: Python 3.11+, requirements.txt with: discord.py, aiohttp, sqlalchemy, pyttsx3, Flask
  Output: /auxilium directory with all module folders created
  Tests: Import all modules without error
  Success: Project scaffolding complete

TODO-AUX-002: ESI authentication + credential management
  Time: 3h
  Input: CCP ESI docs, player API token format
  Output: Secure credential storage (.env file + encryption at rest)
  Tests: Can authenticate and call /universe/names endpoint
  Success: Zero credentials exposed in logs
```

### **Category: ESI Integration**

```
TODO-AUX-010: Async ESI client (aiohttp wrapper)
  Time: 8h
  Input: ESI API docs, current C# client implementation
  Output: /auxilium/eve_api/client.py with methods for: get_character, get_market, get_ships, etc.
  Tests: 10 test scenarios (character data, market data, error handling)
  Success: All queries return correctly formatted JSON; handles rate limits gracefully

TODO-AUX-011: Cache layer (SQLite)
  Time: 4h
  Input: List of high-frequency queries + acceptable staleness thresholds
  Output: /auxilium/eve_api/cache.py with get/set/invalidate methods
  Tests: Cache hit rate >80% for same query within 1 hour
  Success: No redundant API calls for repeated queries within TTL
```

### **Category: Game Logic**

```
TODO-AUX-020: Combat risk scorer
  Time: 6h
  Input: C# combat logic, 10 test scenarios from EVE buddy
  Output: /auxilium/game_logic/combat.py with risk_score() and recommend_actions()
  Tests: 10 scenarios match expert expectations (EVE buddy validates)
  Success: Risk scores correlate with actual combat outcomes in validation scenarios

TODO-AUX-021: Market optimizer
  Time: 4h
  Input: Trading formulas, historical price data
  Output: /auxilium/game_logic/market.py with profit_projection() and trade_recommendation()
  Tests: 5 test scenarios; recommendations beat random by 10%+ ROI
  Success: Trader validates usefulness vs. manual market checking

TODO-AUX-022: Navigation planner
  Time: 5h
  Input: ESI gate data, kill board data, security ratings
  Output: /auxilium/game_logic/navigation.py with route_planner() returning 3 options (safe/medium/risky)
  Tests: Known dangerous regions flagged; safe routes verified
  Success: All recommended routes avoid 95% of dangerous space

TODO-AUX-023: Fleet analyzer
  Time: 4h
  Input: Ship type data, player skill data, historical fleet engagement data
  Output: /auxilium/game_logic/fleets.py with fleet_strength_score() and engagement_recommendation()
  Tests: 10 test fleet compositions; FC validates recommendations
  Success: FC feedback: "This matches my tactical expectations"


<!-- BLOCK_SEPARATOR -->

# **Category: Game Logic**

> **TAGS**: logic_flows/implementation (1.00), memory/integration (0.30), security/governance (0.20), natural_assistant/deployment (0.50)

> **TYPE**: detail

```

### **Category: Voice Interface**

```
TODO-AUX-030: Speech-to-text integration
  Time: 6h
  Input: SpeechRecognition library docs OR Azure Speech API docs
  Output: /auxilium/voice_interface/stt.py with listen() → parse_command()
  Tests: 50 voice samples (various accents, game terminology)
  Success: >90% accuracy on game-relevant commands; handles misheard inputs gracefully

TODO-AUX-031: Text-to-speech + voice persona
  Time: 4h
  Input: pyttsx3 OR Azure Cognitive Services
  Output: /auxilium/voice_interface/tts.py with speak(text) + apply_persona()
  Tests: 20 representative callouts; player poll >4/5 stars on voice quality
  Success: Voice is EVE-appropriate, professional, engaging

TODO-AUX-032: Discord bot skeleton + command dispatch
  Time: 8h
  Input: discord.py library docs, command list from Part 2
  Output: /auxilium/voice_interface/discord_bot.py with @client.event and @client.command decorators
  Tests: All 5 commands (/analyze, /route, /alert, /market, /fleet) can be invoked
  Success: Commands dispatch to correct handlers; basic responses working

TODO-AUX-033: Response formatting + natural language generation
  Time: 6h
  Input: Game logic results format, EVE terminology guide
  Output: /auxilium/voice_interface/callouts.py with format_combat_response(), format_market_response(), etc.
  Tests: 20 scenario outputs; compare to expected callouts
  Success: Generated responses are accurate, concise, EVE-appropriate
```

### **Category: Echo Integration**

```
TODO-AUX-040: Echo API client
  Time: 4h
  Input: Echo API spec (authentication, endpoints, request/response format)
  Output: /auxilium/echo_integration/client.py with call_echo(prompt, context)
  Tests: Mock Echo; verify request format, response parsing
  Success: Can send and receive Echo messages without errors

TODO-AUX-041: Prompt engineering (domain-specific)
  Time: 8h
  Input: Game logic data format, EVE domain terminology, Echo behavior docs
  Output: /auxilium/echo_integration/prompts.py with functions: make_combat_prompt(), make_market_prompt(), etc.
  Tests: 10 Echo calls return useful, accurate responses (EVE buddy validates)
  Success: Echo responses improve on game logic alone; trusted for recommendations

TODO-AUX-042: Response parsing + type conversion
  Time: 3h
  Input: Sample Echo responses for each domain
  Output: /auxilium/echo_integration/adapters.py with parse_combat_response(), parse_market_response(), etc.
  Tests: Parse all response formats without data loss or type errors
  Success: Echo JSON parsed into usable Python objects
```

### **Category: Edge Computing**

```
TODO-AUX-050: Local server setup (Flask)
  Time: 6h
  Input: Edge compute architecture spec, local-only requirements
  Output: /auxilium/edge_compute/server.py with Flask app listening on localhost:5000
  Tests: POST /command with test payloads; verify localhost-only access
  Success: Server handles 10+ concurrent requests without latency >500ms

TODO-AUX-051: Encryption at rest + TLS for cloud comms
  Time: 6h
  Input: Python cryptography library, ESI token protection requirements
  Output: /auxilium/edge_compute/security.py with encrypt(), decrypt(), verify_cloud_signature()
  Tests: Encrypt player data, decrypt, verify integrity
  Success: All sensitive data encrypted; zero plaintext credentials in files

TODO-AUX-052: Update mechanism (cloud → edge)
  Time: 8h
  Input: Version management requirements, rollback strategy
  Output: /auxilium/edge_compute/admin.py with check_for_updates(), apply_update(), rollback()
  Tests: Deploy 5 updates; simulate bad update and verify rollback
  Success: Updates deploy cleanly; errors trigger automatic rollback
```

---

## **PART 6: LAUNCH PLAN**

### **6A. Hosting & Infrastructure**

**Compute:**
- **Local:** Auxilium runs on player hardware (edge computing) - $0 cost to David
- **Cloud:** Echo reasoning runs on cloud infrastructure (David's cost, TBD)
- **Scaling:** If 100 players running edge instances simultaneously:
  - Local: No impact (distributed load)
  - Cloud: Echo API calls scale (cost grows with usage)
- **Failover:** If cloud fails, edge instances fall back to local game logic only (degraded but functional)

**Database:**
- **Local:** SQLite cache on player hardware (~50MB per player)
- **Cloud:** PostgreSQL for Echo usage tracking / aggregate stats (TBD)
- **Backup:** Player data never leaves local hardware (privacy + compliance)

**Discord Integration:**
- **Bot Token:** Stored in .env file (local on David's machine or hosting)
- **Rate Limiting:** Discord allows 50 API calls/sec; Auxilium estimated 5-10 calls/sec per 100 active players (safe margin)
- **Monitoring:** Discord bot uptime tracked via Discord.py logging

**Payment (Stripe):**
- **Mode:** Sandbox (testing) for beta, live after 10 beta customers
- **When:** Week 3-4 of private beta (after EVE buddy validates product)
- **Webhook:** Payment confirmation triggers Discord notification + premium tier activation
- **Refund:** 14-day window; full refund if customer unhappy

**Example Architecture:**
```
Edge Computing (Player Hardware)
├─ Voice interface (STT/TTS)
├─ Game logic (combat, market, navigation)
├─ ESI cache (SQLite)
└─ Local server (listens on localhost:5000)

Cloud Infrastructure
├─ Echo reasoning API (cloud)
├─ Discord bot (hosted or local)
├─ Stripe payment processing
└─ Telemetry logging (usage tracking)

Cost Model (Phase 1)
David pays: Echo API calls (TBD per call cost)
Players pay: $9.99/mo for premium tier
Infrastructure: $0 (edge computing) + Echo API costs
```

---

### **6B. Marketing & Customer Acquisition**

**Pre-Launch (Week -1, Dec 23-29):**
- **Social:** Identify EVE Reddit communities (r/Eve, r/Echoes), Discord servers
- **Content:** Write blog post: "I built a voice assistant for EVE. Here's what changed my gameplay."
- **Launch prep:** Create landing page (Auxilium website or Discord invite link)
- **Target reach:** 50-100 people exposed to concept

**Beta Launch (Week 0-1, Jan 6-12):**
- **Soft launch:** 1 beta tester (EVE buddy) gets free access
- **Goal:** Proof of concept; iterate on feedback
- **Success:** EVE buddy says "This is cool, I'd use it" after 2 hours

**Streamer Seeding (Week 2-4, Jan 13-Feb 3):**
- **Target:** 3-5 EVE streamers (500-5K viewers each, respected community)
- **Offer:** 3 months free premium tier (no $)
- **Condition:** Authentic gameplay integration (not forced promotion)
- **Expected reach:** 50K+ players exposed to Auxilium in action
- **Success:** 2+ streamers actively using it on streams; player questions "How do I get this?"

**Public Launch (Week 5-8, Feb 3-24):**
- **Case Study:** Blog post: "Auxilium in private beta: Here's what 200 players learned"
- **Social:** Reddit post in r/Eve + gaming subreddits (target: 5K upvotes, 500K impressions)
- **Discord:** Announce in EVE community servers + gaming Discord communities
- **Pricing:** Freemium model goes live ($9.99/mo for premium)
- **Promotion:** Partner with top EVE blogs/communities for launch buzz
- **Target reach:** 10K-50K players; 50-200 paying customers

**Success Metrics (Week 8):**
- 500-1K free tier signups
- 25-75 paying customers
- $250-$750 monthly recurring revenue
- 3-5 streamer testimonials
- 10+ Reddit posts (organic community chatter)
- Community adoption rate: 10-15% of reached players converting to free tier

---

### **6C. Scaling Plan (If Demand Exceeds Capacity)**

**Scenario 1: Echo API costs explode**
- **Symptom:** Cost per player call exceeds revenue per customer
- **Trigger:** If margin <60%
- **Solutions:**
  1. Optimize prompts (fewer tokens to Echo)
  2. Batch queries (less frequent calls)
  3. Raise price ($14.99/mo or tier model)
  4. Migrate to cheaper reasoning engine

**Scenario 2: Too many concurrent edge instances**
- **Symptom:** Echo cloud can't handle all simultaneous requests
- **Trigger:** Queue delays >5 seconds
- **Solutions:**
  1. Queue prioritization (PvP combat = highest priority)
  2. Horizontal scaling (more Echo API resources)
  3. Degraded mode (local game logic without Echo for some queries)

**Scenario 3: Support volume too high**
- **Symptom:** >10 Discord support messages/day
- **Trigger:** Set threshold at design time
- **Solutions:**
  1. Publish FAQ (most common issues)
  2. Self-service Discord bot (answer common questions automatically)
  3. Community moderators (trusted players help troubleshoot)

**Scenario 4: Player churn rising**
- **Symptom:** >20% monthly churn (customers canceling)
- **Trigger:** Track churn rate weekly
- **Solutions:**
  1. Gather feedback (why are they leaving?)
  2. Add features (combat alerts, new use cases)
  3. Price adjustment (if too expensive, lower price + higher volume)

---

### **6D. Operational Readiness (Before 1st Customer Pays)**

**Tests to run:**

1. **End-to-End Test**
   - [ ] Player uses voice command
   - [ ] Auxilium processes + responds
   - [ ] Discord notification posts
   - [ ] Stripe payment processes (mock)
   - [ ] Premium tier activates
   - Result: Zero manual intervention

2. **Failure Scenarios**
   - [ ] ESI API goes down → Auxilium degrades gracefully (uses cache)
   - [ ] Echo API fails → Local game logic responds (degraded)
   - [ ] Discord bot crashes → Auto-restarts
   - [ ] Stripe webhook fails → Manual review + retry
   - Result: All failures handled; customer experience degraded but not broken

3. **Scale Test**
   - [ ] 10 concurrent voice commands
   - [ ] 100 price alerts active
   - [ ] 5 edge instances running simultaneously
   - Result: No errors, latency <2 seconds

4. **Payment Test**
   - [ ] 5 test Stripe payments (success + decline scenarios)
   - [ ] Verify webhook fires correctly
   - [ ] Verify premium tier activates/deactivates
   - Result: Payment flow works end-to-end

5. **Voice Quality Test**
   - [ ] 20 voice samples from different players
   - [ ] STT accuracy >90%
   - [ ] TTS quality >4/5 stars
   - Result: Players satisfied with voice experience

6. **Security Test**
   - [ ] No ESI tokens in logs
   - [ ] Local encryption verified
   - [ ] Discord bot token secured
   - [ ] Player data never leaves local hardware
   - Result: Zero security issues found

7. **Discord Integration Test**
   - [ ] All 5 commands work (/analyze, /route, /alert, /market, /fleet)
   - [ ] Notifications post correctly
   - [ ] Error messages are helpful
   - Result: All Discord features functional

**Success Criteria:** All 7 test categories pass with 0 issues. Ready for beta.

---

### **6E. Metrics to Track (From Day 1)**

**Revenue:**
- New premium customers/week
- Monthly recurring revenue (MRR)
- Customer acquisition cost (CAC) = marketing spend / new customers
- Customer lifetime value (LTV) = avg customer spend * retention months
- Churn rate = % customers canceling per month

**Product:**
- Voice command success rate (% that don't error)
- Average response time (target: <2 seconds)
- ESI cache hit rate (% queries served from cache)
- Echo API accuracy (% of recommendations marked helpful by players)
- Player feature usage (which features used most?)

**Operations:**
- Voice interface uptime %
- Discord bot uptime %
- Error rate (% of commands that fail)
- Support requests/week
- Edge instance health (uptime per player)

**Financial:**
- Revenue - costs = profit/week
- Margin % (profit / revenue)
- Runway months (at current burn)

**Tracking:** Discord #metrics channel posts weekly summary (automated).

---

### **6F. Kill Decision Criteria (Know When to Stop)**

Product fails if (after 4 weeks):
- ❌ <5 paying customers OR <$250 MRR
- ❌ >30% churn (customers leaving fast)
- ❌ Margin <50% (costs too high to sustain)
- ❌ >20% error rate (unreliable, players don't trust it)
- ❌ Customer satisfaction <3/5 stars

**If product fails:**
- [ ] Shut down marketing (stop burning money)
- [ ] Take 1-week retrospective: What went wrong?
- [ ] Decide: Pivot or archive?
- [ ] Move David to next product
- Total sunk time: <6 weeks
- Total sunk cost: <$500

---

### **6G. Launch Timeline (Week-by-week)**

**Week -2 to -1 (Dec 23-29): Final Prep**
- [ ] Testing complete (all 7 categories pass)
- [ ] Marketing materials ready (blog post, social copy, landing page)
- [ ] Payment processing tested (Stripe sandbox verified)
- [ ] Hosting verified (local + cloud ready)
- [ ] Telemetry flowing (metrics dashboard ready)

**Week 0 (Jan 6): Soft Launch (Beta)**
- [ ] EVE buddy signed up
- [ ] 1-2 hours gameplay with Auxilium
- [ ] Feedback collected
- [ ] Iteration on UX/performance

**Week 1-2 (Jan 13-26): Early Beta**
- [ ] 5 additional beta customers (friends/Discord community)
- [ ] Testimonials collected
- [ ] 2-3 iterations based on feedback

**Week 3-4 (Jan 27-Feb 9): Streamer Seeding**
- [ ] 3-5 streamers invited (free premium tier)
- [ ] Streamers integrate Auxilium into their broadcasts
- [ ] Community questions ("How do I get this?")

**Week 5-8 (Feb 10-Feb 24): Public Launch**
- [ ] Freemium model goes live ($0 free tier, $9.99/mo premium)
- [ ] Public announcement (Reddit, Discord, blog)
- [ ] Stripe live payments (not sandbox)
- [ ] First paying customers arrive
- [ ] Weekly metrics review

**End of Week 4 (Feb 3): Decision Point**
- If >$500/month revenue trending: FUND IT (expand features)
- If $250-500/month: Keep going (monitor churn)
- If <$250/month: KILL IT (pivot to next product)

---

## **PART 7: NEXT IMMEDIATE ACTIONS**

### **This Week (Dec 19-24)**

**David's Tasks:**
- [ ] Contact EVE buddy: Confirm availability for beta (Week of Jan 6)
- [ ] Gather C# codebase files: Send to Haiku for assessment
- [ ] Marketing assets: List existing persona images + identify voice talent needs

**Haiku's Tasks:**
- [ ] Create C# code assessment checklist (ready for Week of Dec 30)
- [ ] Begin pricing model analysis (cloud API costs + edge computing feasibility)

### **Week of Dec 30**

**David's Tasks:**
- [ ] Streamer research: Identify 5 target EVE streamers (500-5K viewers, respected)
- [ ] Confirm voice talent sourcing (budget + timeline)

**Haiku's Tasks:**
- [ ] Complete C# codebase audit (migration estimate + code salvage plan)
- [ ] Finish pricing model + edge computing technical spec
- [ ] Begin Python architecture design

**GPT-4o (Coding Agent) Tasks:**
- [ ] Stand by for Jan 6 start of Python port (infrastructure ready)

### **Week of Jan 6** 

**Execute Beta Launch:**
- [ ] Beta tester (EVE buddy) begins using Auxilium
- [ ] Coding agent starts Python migration
- [ ] Weekly sync with beta tester (feedback loop)

---

## **SUCCESS CRITERIA (GATE 5 BUILD READY)**

To lock BUILD_READY.md and authorize GPT-4o to start building:

- ✅ PRODUCT_SPEC_1_AUXILIUM.md complete and locked (this document)
- ✅ C# codebase assessed (migration plan clear)
- ✅ Pricing model finalized (cost analysis + edge computing spec complete)
- ✅ Marketing assets inventory complete (what's ready vs. what needs building)
- ✅ EVE buddy confirmed as beta tester (timeline locked)
- ✅ Streamer target list identified (top 5 with contact strategy)
- ✅ Technical architecture approved (Echo integration design clear)
- ✅ David approval: "Build this product" ✓



<!-- BLOCK_SEPARATOR -->

# **SUCCESS CRITERIA (GATE 5 BUILD READY)**

> **TAGS**: logic_flows/implementation (1.00), operations/governance (0.50), admin/documentation (0.30)

> **TYPE**: detail

---

## **DOCUMENT GOVERNANCE**

**Replaces:** Old PHASE_1_SELECTION.md (single-product focus)  
**Owner:** David (HaiberDyn)  
**Updated by:** Haiku agent (post-decision only)  
**Next review:** Post-launch (Feb 15, 2025)  
**Update rules:** Only update if major pivot required; otherwise create new document for iterations

**Related Documents:**
- MASTER_PLAN.md (overall strategy + gates)
- BUILD_READY.md (will contain Gate 5 approval)
- SESSION_CONTEXT.md (continuation handoff)

