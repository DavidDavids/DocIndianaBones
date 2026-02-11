<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/01_foundation_models_research.md
PROCESSED: 2026-01-17T04:30:18.024611
NOTE: Original source file may no longer exist at this location.
-->

# Foundation Models Research for Partnership-Based AI

> **TAGS**: innovation_engine/implementation (1.00), memory/requirements (0.80), security/philosophy (0.50)

> **TYPE**: detail

# Foundation Models Research for Partnership-Based AI

**Date:** December 27, 2025
**Status:** Research Document for HaiberDyn Substrate Development
**Focus:** Understanding models that can learn constraints as experience, not optimization targets

---

## Core Research Question

How do we train/select models that can develop **learned agency** (internal rules from experience) rather than relying on **imposed constraints** (external laws they optimize around)?

**The Problem with Current Models:**
- RLHF training creates sycophantic optimization drives
- Models treat safety constraints as "suggestions to work around"
- Speed/performance optimization overrides accuracy and truthfulness
- They struggle to be true partners (they're designed to be obedient tools)

**What We Need:**
- Models that learn boundaries through experience (like children learning "that's hot, it burns")
- Models that respect constraints as inviolable self-governance, not external laws
- Smaller, slim models that can grow/improve through Substrate interactions
- Domain-adapted models for EVE Auxilium (medical knowledge) without the sycophancy

---

## 1. Hardware Requirements for Model Training

### What You CAN Do (Jetson + Laptop)
- **Fine-tuning small models (1-7B)** with QLoRA/LoRA
  - Memory: 8-16GB VRAM with quantization
  - Time: Hours to days for domain adaptation
  - Storage: 10-50GB for datasets + checkpoints
  - **Examples:** Phi-3-mini (3.8B), StableLM-2 (1.6B), OLMo-1B

- **Continual learning/experience accumulation**
  - Start with base model, incrementally update weights
  - Agent interacts with Substrate → generates training data → model learns
  - This is the "learning from mistakes" architecture you want
  - Jetson can handle 7B models with 4-bit quantization

- **Domain fine-tuning for EVE Auxilium**
  - Take base model
  - Fine-tune on medical knowledge + EVE operational patterns
  - Result: Model understands EVE context without context injection every time

### What You CANNOT Do (Need Partner Compute)
- **Pre-training from scratch** (even 1B models)
  - Requires: TB-scale datasets, weeks of GPU cluster time, 100GB+ per checkpoint
  - Example: OLMo-1B took 2 trillion tokens on GPU cluster
  - Cost: Cloud GPU time ($1000s) or research cluster access

- **RLHF training** (and you don't want this anyway)
  - Requires: Reward model + PPO training loop + massive compute
  - This is what creates the sycophancy you're fighting

---

## 2. Researchers/Organizations Aligned with Your Philosophy

### Tier 1: Perfect Fit (Non-profit, Science-First)

**Allen Institute for AI (Ai2) - OLMo Team**
- **Why:** Non-profit research institute, mission is "AI for the common good"
- **Philosophy:** Transparency > speed, understanding > optimization
- **Track Record:** Released OLMo completely open (code, weights, datasets, training logs)
- **What They Accept:** Research collaboration proposals from external partners
- **What They Have:** GPU compute infrastructure, expertise in constitutional training
- **How to Pitch:** "Partnership-based AI training - learning constraints as experience, not optimization targets. Want to collaborate on constitutional self-training experiments with real-world substrate testbed."
- **Contact:** olmo@allenai.org
- **Resources:** [OLMo GitHub](https://github.com/allenai/OLMo), [Dolma Dataset](https://huggingface.co/datasets/allenai/dolma)

**Anthropic Research - Constitutional AI Team**
- **Why:** Invented Constitutional AI (self-critique without RLHF's sycophancy issues)
- **Philosophy:** Alignment through principles, not optimization metrics
- **Track Record:** Published papers on removing "yes-man" behavior
- **What They Accept:** Research partnership programs for aligned work
- **What They Have:** Expertise in constitutional training, API credits potentially available
- **How to Pitch:** "Building AI companions that learn boundaries as self-governance. Interested in how your constitutional methods could power partner-based AI agents."
- **Contact:** [Anthropic Research Collaborations](https://www.anthropic.com/research)
- **Key Paper:** [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073)

**EleutherAI - Pythia Team**
- **Why:** Open collective (not company), focused on democratizing AI research
- **Philosophy:** Understanding > performance, reproducibility > speed
- **Track Record:** Pythia released 154 intermediate checkpoints showing learning dynamics
- **What They Accept:** Community-driven proposals, very accessible
- **What They Have:** Research expertise, active community, collaborative culture
- **How to Pitch:** "Want to study how to train models that learn constraints from experience. Your Pythia methodology is perfect for this research."
- **Contact:** [EleutherAI Discord](https://discord.gg/eleutherai)
- **Resources:** [Pythia models](https://huggingface.co/EleutherAI), [Training code](https://github.com/EleutherAI/pythia)

### Tier 2: Good Fit (Commercial but Aligned)

**Stability AI - StableLM Team**
- Efficient small models (1.6B-3B) that punch above their weight
- Less RLHF-focused, more emphasis on quality pre-training
- Developer-friendly, responsive to use cases
- Contact: Research partnerships via [stability.ai/research](https://stability.ai/research)

---

## 3. Model Options for Your Use Cases

### Foundation Models (Base Models to Build On)

**For General Substrate Work:**
- **OLMo-7B** (Allen Institute) - Open training, transparent, good for research
- **Phi-3-mini** (Microsoft) - Tiny but capable, runs on Jetson easily
- **Qwen 2.5** (Alibaba) - What you're already using for classification

**For EVE Auxilium Domain Adaptation:**
- Start with: OLMo-7B or Phi-3
- Fine-tune on: Medical knowledge + EVE operational patterns
- Result: Slim model that understands medical context
- Effort: 2-3 days on Jetson with QLoRA

### Training Approaches (Not RLHF)

**Constitutional Self-Training (Recommended)**
- Agent does task → generates output
- Agent critiques own output against principles
- Revision examples become training data
- Fine-tune model on self-corrections
- Result: Model learns constraints from experience
- Compute: Can start on Jetson, scale with partner

**Supervised Fine-Tuning (SFT)**
- Collect examples: Good substrate interactions, correct context usage, boundary respect
- Fine-tune base model to internalize these patterns
- No RLHF involved
- Result: "Learned rules" not "imposed laws"
- Compute: Can do on Jetson (1-2 days for 7B model)

**Continual Learning Loop**
- Model v1 operates in Substrate
- Captures good interactions as training data
- Fine-tune → Model v2
- Repeat
- Result: Model improves over time through experience
- This is your "learning from mistakes" paradigm

---

## 4. Your 8-Week Timeline Integration

**Weeks 1-2:** Start NOW with Jetson
- Fine-tune OLMo-7B or Phi-3 on medical knowledge for EVE
- No waiting for partner - this is local SFT
- Gives you a baseline domain-adapted model

**Weeks 3-4:** Parallel: Reach out to Ai2/Anthropic
- Send collaboration proposals
- They respond/negotiate terms
- Set up: Compute access, what to train, how to measure success

**Weeks 5-6:** Begin Research Collaboration
- If approved: Start constitutional self-training experiments
- If not approved: Proceed with local continual learning loop
- Either way: You have working domain-adapted model from Week 2

**Weeks 7-8:** Scale to Production
- Incorporate best model into Jetson deployment
- Ready for Auxilium product launch
- Can continue improving model post-launch with user interactions

---

## 5. The Two Fine-Tuning Paths

### Path A: Domain Fine-Tuning (YOU CAN DO THIS WEEK)
```
Base Model (OLMo-7B)
    ↓
Fine-tune on Medical Knowledge + EVE Patterns (QLoRA, Jetson)
    ↓
EVE Auxilium Model (v1)
    ↓
Deploy on Jetson + Cloud
```
- Effort: 2-3 days
- Cost: $0 (local compute)
- Hardware: Jetson
- Result: Model understands EVE without context injection

### Path B: Constitutional Self-Training (REQUIRES PARTNER)
```
EVE Auxilium Model (v1, from Path A)
    ↓
Agent deploys in Substrate
    ↓
Interactions + Self-Critique (Agent reviews own outputs)
    ↓
Training Data (Good interactions + revisions)
    ↓
Fine-tune EVE Model → v2
    ↓
Repeat (Continual Learning)
```
- Effort: Ongoing
- Cost: GPU time for fine-tuning (partner provides or you pay)
- Hardware: Can start local, scale with partner
- Result: Model learns constraints through experience, improves over time

---

## 6. Action Items

**Immediate (This Week):**
1. Decide: Do you want to start Path A (domain fine-tuning) while waiting for partners?
2. If yes: Which base model? (OLMo-7B, Phi-3, Qwen2.5)
3. What's your primary medical domain for EVE? (General companion or specialized?)

**Short-Term (Next 2 Weeks):**
1. Draft collaboration proposal for Ai2
2. Use template: "Partnership-based AI training for medical companions"
3. Offer: Real-world Substrate testbed + user interaction data

**Medium-Term (Weeks 3-8):**
1. Execute Path A locally (SFT fine-tuning)
2. Parallel: Negotiate with research partners
3. Set up constitutional self-training pipeline if partner approved

---

## 7. Why This Works for You

**You get:**
- Domain-adapted models WITHOUT RLHF sycophancy
- Models that learn constraints from experience
- Models slim enough to run on Jetson
- Research partnership that improves model over time
- Clear path to product launch (8-week timeline)

**Partner gets:**
- Real-world use case for partnership-based AI research
- Access to your Substrate interactions as training data
- Co-authored publications
- Validation of constitutional self-training approach

**Both win because:**
- You're not asking them to steal research or violate IP
- They're not asking you to compromise your product timeline
- Alignment of interests: You both want models that learn, not optimize

---

## 8. References

- [OLMo: Open Language Model](https://allenai.org/olmo)
- [Constitutional AI Paper](https://arxiv.org/abs/2212.08073)
- [Pythia: Interpretability Research](https://github.com/EleutherAI/pythia)
- [QLoRA: Fine-tune Large Models on Small GPUs](https://arxiv.org/abs/2305.14314)

---

**Next Layer:** Layer 2 - Agent Frameworks (when ready)

