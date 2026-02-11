<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/BACKUP_STORAGE_PLAN.md
PROCESSED: 2026-01-17T16:55:23.646956
NOTE: Original source file may no longer exist at this location.
-->

# BACKUP & STORAGE PLAN - Ground Truth Foundation

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.70), memory/operations (0.30)

> **TYPE**: detail

# BACKUP & STORAGE PLAN - Ground Truth Foundation

**Date:** December 20, 2025  
**Status:** Planning Phase - Needs Approval Before Implementation

---

## 📊 CURRENT STATE (Verified)

### Running Services
- ✅ Vaultwarden (local password manager) - Port 8888
- ✅ Haiberdyn Admin - Port 7712 (unhealthy state)
- ✅ Haiberdyn Agent - Port 7701
- ✅ Haiberdyn Memory - Port 7711 (unhealthy state)
- ✅ Open WebUI - Port 3000
- ✅ Ollama - Port 11434
- ✅ SearXNG - Port 9070

### File Storage
- Local: `/mnt/c/HaiberDyn-Local/github/` (persistent mount)
- OneDrive: `/mnt/c/Users/cmast/OneDrive/` (available)
- Google Drive: Not mounted yet
- Task System: `/mnt/c/HaiberDyn-Local/github/tasks/definitions/` (Polaris batches here)
- Confetti Encryption: `/mnt/c/HaiberDyn-Local/github/ConfettiEncryption/confetti_encryption.py` (exists, not integrated)

### Current Task System
- **POLARIS-BATCH-001.md** - Defined
- **POLARIS-BATCH-002.md** - Defined
- **SUBSTRATE-BATCH-001.md** - Defined
- Tasker system: `/mnt/c/HaiberDyn-Local/github/HaiberDyn_Substrate/task_system/`

---

## 🎯 PROPOSED PLAN

### Phase 1: Setup Local Persistent Storage (Short Term)

**Goal:** Ensure Polaris files have guaranteed persistent home before cloud backup

**Steps:**
1. Create dedicated directory for Polaris data:
   ```
   /mnt/c/HaiberDyn-Local/github/HaiberDyn/Operational_Data/polaris/
   ```
2. Subdirectories:
   - `batch_definitions/` - Task batch YAML/MD files
   - `conversions/` - Polaris conversion output
   - `cache/` - Working files

3. Verify mount persistence:
   - Confirm `/mnt/c/HaiberDyn-Local/` is persistent (not ephemeral)
   - Document mount point in config

---

### Phase 2: Confetti Key Management (Medium Term)

**Goal:** Generate and secure Confetti encryption key using Vaultwarden

**Steps:**
1. Generate Confetti key:
   ```
   python3 /ConfettiEncryption/confetti_encryption.py --generate-key
   ```
   Output: 256-bit encryption key

2. Store key in Vaultwarden (local, port 8888):
   - Create vault entry: `CONFETTI_ENCRYPTION_KEY`
   - Secure note field with key material
   - Access via Vaultwarden API when needed

3. Never:
   - Store on disk unencrypted
   - Commit to git repo
   - Leave in environment variables

---

### Phase 3: Cloud Storage Configuration (Medium/Long Term)

**Goal:** Setup 2-part Confetti split across OneDrive and Google Drive

**Requirements:**
1. **OneDrive Setup** (already mounted at `/mnt/c/Users/cmast/OneDrive/`)
   - Create: `/mnt/c/Users/cmast/OneDrive/HaiberDyn/confetti_part_a/`
   - Store: First half of encrypted backup

2. **Google Drive Setup** (needs mounting)
   - Mount Google Drive to: `/mnt/c/Users/cmast/GoogleDrive/`
   - Create: `/mnt/c/Users/cmast/GoogleDrive/HaiberDyn/confetti_part_b/`
   - Store: Second half of encrypted backup

3. **Backup Flow:**
   - Encrypt data with Confetti key from Vaultwarden
   - Split ciphertext: Part A (OneDrive) + Part B (Google Drive)
   - Neither part alone is usable without the other
   - Key stays in Vaultwarden (not in cloud)

---

### Phase 4: Admin UI Configuration (Later)

**Goal:** Build admin interface to configure cloud storage

**Future task:** Build settings page that allows:
- Entering OneDrive credentials
- Entering Google Drive credentials
- Testing backup/restore functionality
- Scheduling automatic backups

---

## 🔄 WORKFLOW - How It Works

### For Polaris Data Storage Right Now:
```
1. Polaris generates conversions/results
2. Stored in: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Operational_Data/polaris/
3. Persists on disk (mounted, not ephemeral)
4. Ready for testing before cloud backup
```

### For Eventual Cloud Backup:
```
1. Admin configures OneDrive + Google Drive paths
2. System reads Confetti key from Vaultwarden
3. Encrypts Polaris data with key
4. Splits encrypted data: Part A + Part B
5. Uploads Part A → OneDrive
6. Uploads Part B → Google Drive
7. Both parts required to decrypt (secure by design)
```

---

## ✅ IMMEDIATE ACTIONS NEEDED

1. **Create local storage directory:**
   ```bash
   mkdir -p /mnt/c/HaiberDyn-Local/github/HaiberDyn/Operational_Data/polaris/{batch_definitions,conversions,cache}
   ```

2. **Verify mount persistence:**
   - Confirm `/mnt/c/HaiberDyn-Local/` doesn't clear on reboot
   - Document in config

3. **Integrate Vaultwarden for key storage:**
   - Identify Vaultwarden API endpoint (local, port 8888)
   - Create method to store/retrieve Confetti key
   - Test key lifecycle

4. **Mount Google Drive:**
   - Setup Google Drive filesystem mount
   - Create HaiberDyn directory structure

---

## 📋 INTEGRATION WITH TASKER

**Current:** Tasker drives tasks (GPT-4o for code writing, Haiku for review/simple)

**Proposed:** Extend to include Polaris operations
```
Task -> Tasker routes to GPT-4o (code generation)
     -> Results stored in Operational_Data/polaris/
     -> Later: Confetti backup to OneDrive + Google Drive
```

---

## ⚠️ OPEN QUESTIONS (Need Your Input)

1. **Mount persistence:** Is `/mnt/c/HaiberDyn-Local/` guaranteed persistent across reboots? Yes that is where we have created our local mounts storage for now.

2. **Google Drive:** How should we mount it? (rclone, google-drive-ocamlfuse, etc.)  Lol no idea... I was assuming we wouldn't mount it but rather interface via API calls.

3. **Vaultwarden API:** Should we access it via:  if its on port 8888 it needs to get moved to something safer, we shouldn't have anything running from 8000-8999 they are just too commonly used. We should definitely use the api.. think of it like our low tech version of a azure key vault.  Bitwarden Cloud is what we will setup as our offsite backup for vaultwarden.  So we will have local vaultwarden for day to day use and bitwarden cloud for offsite backup.  As for access method:
   - Local HTTP (port 8888)?
   - Local database directly?
   - Command-line tool?

4. **Backup schedule:** Automatic or manual trigger only for now? Hybrid, Automatic trigger.  Since we are accessing it via api we know when there is a change and should write to both locations if we are talking about keys.  but this also pertains to updating tasks...  this needs to be handled as part of a transaction so both locations are always in sync. And so any issue anywhere is immediately considered a critacal failure in the system until resolved.

5. **Admin UI timeline:** Build immediately or defer to Phase 2?
We're going to need a way to say what accounts and whatever logins etc for the cloud spaces and we need that to be real with proper key storage as well... I think that means its time to also use the storage system to also put our admin config somewhere with cloud backup as well. And to keep the keys stored from there inside vaultwarden as well.  So I think we need to build this sooner rather than later.
---
We are super close to getting some of this real... so its important we get these things in place in order to build against this as we move forward.

## 🚀 READY TO PROCEED?

This plan:
- ✅ Uses existing infrastructure (Vaultwarden already running)
- ✅ Respects local persistent storage (not ephemeral)
- ✅ Separates concerns (local → encrypted → cloud)
- ✅ Doesn't commit keys to git
- ✅ Leverages your existing OneDrive mount
- ⏳ Defers costly cloud integration until needed

**Next step:** Your approval + answers to open questions above.

Then I can implement Phase 1 (local storage) immediately without burning tokens on speculation.

