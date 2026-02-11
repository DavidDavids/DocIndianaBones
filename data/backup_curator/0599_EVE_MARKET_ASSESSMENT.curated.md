<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/EVE_MARKET_ASSESSMENT.md
PROCESSED: 2026-01-17T16:55:28.571216
NOTE: Original source file may no longer exist at this location.
-->

# EVE ONLINE: MARKET & TECHNICAL ASSESSMENT

> **TAGS**: innovation_engine/philosophy (1.00), logic_flows/implementation (0.40), business_vision/governance (0.30)

> **TYPE**: vision

# EVE ONLINE: MARKET & TECHNICAL ASSESSMENT

**Research Date:** December 19, 2025  
**Purpose:** Document why EVE is ideal for Auxilium, and what competitive advantages exist  
**Preserved From:** Strategic brainstorm on voice interface for complex game + immersive HMD use case

---

## MARKET FUNDAMENTALS

### Player Base & Revenue

**Official Data Points:**
- **Peak Concurrent:** 65,413 players (January 2013 record)
- **Total Subscribers (Historical):** 500K+ at peak (early 2010s)
- **Current (2025):** Estimated 50-100K active subscriptions (stable, mature game)
- **Player Demographic:** ~90% male, average age ~27, average playtime ~17 hours/week
- **Spending Pattern:** $15-60/month on PLEX (premium currency), with hardcore players $60-300/month

**Revenue Reality:**
- Most players don't spend additional on third-party tools (free)
- Some spend $5-20/mo on add-ons/services (proven willingness to pay)
- EVE players are "sticky" (high LTV due to investment in game progression)
- Switching costs are HIGH (if Auxilium becomes integral, hard to leave)

**Market Addressable (TAM):**
- **Free Tier:** 50-100K EVE players (existing audience)
- **Premium Tier:** 5-20K of those (10-20% conversion to paid, same as typical SaaS)
- **Conservative Revenue:** 1K players × $10/mo = $10K/mo at scale
- **Optimistic Revenue:** 10K players × $10/mo = $100K/mo (unlikely but possible with viral distribution)
- **Realistic Year 1:** $5-30K/mo (depending on streamer seeding success)

---

## TECHNICAL LANDSCAPE

### EVE APIs & Third-Party Tool Ecosystem

**CCP Games Approach to Third-Party Development:**
- **ESI API (EVE Swagger Interface):** Public REST API, well-documented, actively maintained
- **CCP Support Level:** Encouraging (they see third-party tools as extending player engagement)
- **Third-Party Tool Directory:** Official listing for legitimate tools
- **Rate Limits:** Reasonable (most tools operate without hitting limits)
- **Authentication:** OAuth2 (players authorize tool access)

**Existing Third-Party Tools (Competition Landscape):**

| Tool | Purpose | Adoption | Monetization |
|------|---------|----------|--------------|
| **EVEMon** | Character tracking, planning | High (old guard) | Free/donation |
| **EFT (Fitting)** | Ship fitting optimizer | Very High | Free |
| **Eve Echoes Mobile** | Mobile EVE experience | Medium | Free (Netease) |
| **Zkill Board** | Kill history database | High | Free + ads |
| **Tripwire** | Wormhole mapping | Medium (niche) | Free/donation |
| **None for Voice Assistance** | (Market gap) | - | - |

**Key Insight:** Players actively adopt tools that enhance gameplay. ESI API is stable + well-supported. **ZERO existing voice assistants** = clear market gap.

---

### Game Complexity (Why Voice Interface Matters)

**EVE Online is Complex:**

**Navigation:**
- 8,000+ star systems (discoverable space)
- 200+ regions (political subdivisions)
- Player-vs-Player warfare = security ratings matter (0.0 = dangerous)
- Route planning requires: safest path vs. fastest path vs. most profitable path (trade-offs)
- Decision: "Should I go through high-sec (safe, slow) or null-sec (fast, risky)?"

**Combat:**
- 500+ ship types (with variants)
- 1000+ modules (weapons, defenses, utilities)
- Rock-paper-scissors dynamics (each ship counters another)
- Real-time combat (decisions happen in seconds)
- Fleet warfare (100-1000+ pilots coordinated)
- Decision: "Can I beat this opponent? Should I engage or warp away?"

**Market:**
- Billions of items traded daily
- Price fluctuations based on wars, nerfs, patches
- Profit opportunities for traders (if they can spot them fast)
- Arbitrage opportunities (buy cheap region A, sell expensive region B)
- Decision: "Is this price good? Should I buy now or wait?"

**Why Voice Interface Is Perfect:**
- Hands stay on flight controls during combat
- Eyes stay on game, not alt-tabbed to third-party apps
- Voice commands are faster than mouse clicks (combat-critical)
- Intimate voice interaction feels like "real crew on your ship"
- Especially powerful with HMD (no screen = voice is only interface)

---

### Immersion & HMD Play (Future-Proofing)

**Current EVE Experience:**
- Monitor/mouse/keyboard
- Requires alt-tabbing to external tools
- Vision divided between game + tool windows
- Voice interface is "nice-to-have"

**EVE with HMD (Head-Mounted Display):**
- No monitor (only virtual displays inside headset)
- Hands on HOTAS (flight stick + throttle)
- Voice becomes PRIMARY interface (only hands-free option)
- Immersion multiplies (literally in a spaceship)
- Voice assistant becomes ESSENTIAL (not optional)

**CCP's Investment in VR:**
- CCP previously had "EVE Valkyrie" (VR spinoff, failed but showed interest)
- EVE Online gets periodic VR improvements
- Player demand for VR/HMD integration exists

**Auxilium Advantage with HMD:**
- We're not just a tool, we're the only interface
- Players who adopt HMD will _need_ voice assistant
- We become embedded in their core EVE experience
- Switching costs multiply (can't play VR without our assistant)

---

## COMPETITOR ANALYSIS

### Existing EVE Voice Tools
- **Count:** 0
- **Why:** ESI API is new-ish (mature ~2015+), voice tech was immature until recently (TTS/STT), Echo-level reasoning didn't exist until LLM revolution
- **Window:** 2025 might be the exact moment this becomes viable + valuable

### Generic Discord Bot Competitors
- **ChatGPT Bots:** 10+ different implementations (just ChatGPT + Discord SDK)
- **Adoption:** Medium (fun but not essential)
- **Moat:** None (anyone can replicate with OpenAI API)
- **LTV:** Low ($2-10/mo, easily replaceable)

### Gaming Voice Assistants (Other Games)
- **Wow Addons:** Exist for World of Warcraft, but community-built, not professional
- **League of Legends:** No official voice assistant
- **Final Fantasy XIV:** No voice assistant
- **Minecraft:** No voice assistant (mostly kids game)
- **Lesson:** Gaming voice assistants are rare (opportunity gap)

---

## WHY AUXILIUM WINS (Synthesis)

| Factor | Auxilium | Discord Assistant | EVE Bot #1 Alternative |
|--------|----------|-------------------|------------------------|
| **Market Gap** | 0 competitors | 10+ competitors | Unknown/untested |
| **TAM** | 50-100K EVE players | 500M Discord users | Unknwon |
| **LTV** | $60-180/year | $24-60/year | Unknown |
| **Conversion Ease** | Insider buddy + streamers | Requires viral marketing | Unknown |
| **Technical Moat** | Echo reasoning | ChatGPT API | Unknown |
| **HMD Future** | Perfect fit | Not applicable | Unknown |
| **Timeline to Revenue** | 8 weeks | 12+ weeks | Unknown |
| **Build Complexity** | Medium (domain-focused) | High (multi-vertical) | Unknown |

**Conclusion:** Auxilium has the highest probability of success within 8 weeks, clearest path to revenue, strongest founder advantage, and unique market position.

---

## FINANCIAL MODEL (Conservative Estimate)

### Assumptions

**Player Conversion:**
- Free tier signup: 10% of reached players
- Premium conversion: 10% of free tier (typical SaaS)
- Churn: 5% per month (high, gaming is volatile)

**Reach Scenarios:**

**Conservative (Organic Only):**
- Reach: 5K players (word of mouth, EVE subreddits)
- Free: 500 signups
- Premium: 50 customers × $10/mo = $500/mo

**Aggressive (Streamer + Organic):**
- Reach: 50K players (3 streamers × 500K reach each, minus overlap = ~50K unique)
- Free: 5K signups
- Premium: 500 customers × $10/mo = $5K/mo

**Optimistic (Viral Streamer):**
- Reach: 500K players (if 1 big streamer + organic spillover)
- Free: 50K signups
- Premium: 5K customers × $10/mo = $50K/mo

### Revenue Projection (Year 1)

| Month | Scenario | Players | Revenue | Notes |
|-------|----------|---------|---------|-------|
| **1-2** | Beta | 1-10 | $0 (beta free) | EVE buddy testing |
| **3** | Streamer seed | 100-500 | $50-500 | Early adopters |
| **4** | Public launch | 500-2K | $500-2K | Word spreads |
| **5-6** | Growth | 1K-3K | $1K-3K | Compounding (friends invite) |
| **7-12** | Stabilization | 3K-5K | $3K-5K | Mature churn rate |

**Year 1 Range:** $3K-60K (conservative to optimistic)

### Cost Structure

**Cloud Costs (Monthly):**
- Echo API calls: ~$500-1K/mo (depends on query volume, Echo pricing)
- Storage: ~$50/mo (ESI cache, logs, user data)
- Voice processing (TTS): ~$100-200/mo (depends on usage)
- Discord hosting: $0-100/mo (if self-hosted, $0)
- **Total:** $650-1,400/mo

**Development:**
- Initial Python port: 80 hours (one-time)
- Maintenance: 5 hrs/week (David's time)

**Marketing:**
- Streamer gifts: 3 × $30/mo × 3 months = $270 (one-time)
- Voice talent: $500-2K (one-time)
- **Total:** $770-2,270 (one-time)

### Unit Economics (At Stabilization)

**Per Customer (Monthly):**
- Revenue: $10
- Echo API cost: ~$3-5 (Echo query allocation)
- Storage/infrastructure: ~$1
- **Margin:** $4-6 per customer
- **Gross Margin %:** 40-60%

**Break-Even Point:**
- Fixed costs: ~$1K/mo (Echo, storage, hosting)
- Per-customer margin: $5
- Break-even: 200 paying customers ($2K/mo)
- **Timeline:** Months 4-6 (realistic)

---

## RISKS & MITIGATIONS

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|-----------|
| **EVE players don't want voice** | Fatal (no adoption) | Low | Beta tester validates first |
| **CCP blocks voice tools** | Fatal (forced shutdown) | Low | CCP encourages third-party; operate independently if needed |
| **Echo API costs explode** | High (margin dies) | Medium | Edge computing reduces costs; raise price if needed |
| **Streamer outreach fails** | Medium (slower growth) | Medium | Organic communities + Reddit can bootstrap |
| **Voice quality sucks** | High (churn) | Low | Invest in professional TTS or talent |
| **Players prefer GUI tools** | Medium (limited adoption) | Low | Voice ≠ only interface, just option |
| **Scaling brings support burden** | High (David time explodes) | Medium | Community moderators + FAQ + self-serve |

---

## NEXT STEPS (From Strategic Thinking)

1. **Codebase Assessment:** Evaluate existing C# Auxilium for salvageability
2. **Cost Analysis:** Lock Echo API pricing + edge computing feasibility
3. **Beta Tester Coordination:** Confirm EVE buddy availability (Jan 6 start)
4. **Streamer Research:** Identify 5 target streamers, draft outreach
5. **Voice Talent:** Source professional voice for persona (or choose TTS)
6. **Marketing Assets:** Audit existing imagery, identify gaps
7. **Pricing Model:** Finalize tier structure + free limits (after cost analysis)
8. **Timeline Lock:** Week of Dec 30 → Build starts Jan 6 → Public launch Feb 3-10

---

## PRESERVING THE INSIGHT

**Why This Matters:**
This assessment locks the strategic thinking about why EVE is the right first product. The competitive advantages (zero competitors, insider access, streamer network, existing code, marketing assets) compound. If you pivot later or need to justify the decision, this document explains the reasoning.

**The Human Thinking That Led Here:**
- Recognized that voice interface is _perfect_ for hands-on gaming
- Understood that EVE players are uniquely invested (high LTV community)
- Saw that streamers are distribution lever (unlike generic bot markets)
- Realized HMD future makes voice essential (not optional)
- Connected founder advantage (insider buddy) to market gap (zero competitors)

This is the kind of reasoning that's hard to reproduce. Preserve it.

