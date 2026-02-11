<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/MIGRATION_AND_STORAGE_PLAN.md
PROCESSED: 2026-01-17T04:30:17.424605
NOTE: Original source file may no longer exist at this location.
-->

# HaiberDyn/Substrate Migration & Storage Integration Plan

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), state_management/integration (0.20)

> **TYPE**: ambiguous

# HaiberDyn/Substrate Migration & Storage Integration Plan

**Date:** December 20, 2025  
**Status:** Ready for execution with incremental commits  
**Scope:** Code migration + storage infrastructure setup  

---

## SECTION 1: SUBSTRATE CODE MIGRATION PLAN

### Current State
- **Source:** `/HaiberDyn_Substrate/` (contains working code with deprecated "echo_" naming)
  - `echo_admin/` → should become `Admin/`
  - `echo_agent/` → should become `Agent/`
  - `echo_memory/` → should become `Memory/`
  - Plus: `agent_task_system/`, `pipes/`, `scripts/`, `deployments/`, `tests/`, `task_system/`

- **Target:** `/HaiberDyn/Substrate/` (new clean location, currently empty)
  - `Admin/` (empty)
  - `Agent/` (empty)
  - `Memory/` (empty)

### Migration Steps (Small frequent commits)

**Commit 1: Migrate Admin subsystem**
```bash
# Copy echo_admin → Admin
cp -r HaiberDyn_Substrate/echo_admin/* HaiberDyn/Substrate/Admin/
# Review, commit, push
git add HaiberDyn/Substrate/Admin/
git commit -m "chore: migrate echo_admin to Admin subsystem"
git push origin main
```

**Commit 2: Migrate Agent subsystem**
```bash
# Copy echo_agent → Agent  
cp -r HaiberDyn_Substrate/echo_agent/* HaiberDyn/Substrate/Agent/
# Review, commit, push
git add HaiberDyn/Substrate/Agent/
git commit -m "chore: migrate echo_agent to Agent subsystem"
git push origin main
```

**Commit 3: Migrate Memory subsystem**
```bash
# Copy echo_memory → Memory
cp -r HaiberDyn_Substrate/echo_memory/* HaiberDyn/Substrate/Memory/
# Review, commit, push
git add HaiberDyn/Substrate/Memory/
git commit -m "chore: migrate echo_memory to Memory subsystem"
git push origin main
```

**Commit 4: Migrate support systems**
```bash
# Copy remaining parts: agent_task_system, pipes, scripts, deployments, tests, task_system
cp -r HaiberDyn_Substrate/{agent_task_system,pipes,scripts,deployments,tests,task_system} HaiberDyn/Substrate/
# Review, commit, push
git add HaiberDyn/Substrate/{agent_task_system,pipes,scripts,deployments,tests,task_system}
git commit -m "chore: migrate task systems, pipes, and deployment configs"
git push origin main
```

**Commit 5: Update imports/references (per subsystem)**
```bash
# For each subsystem, update imports that reference "echo_" paths
# Example: sed 's|HaiberDyn_Substrate|HaiberDyn/Substrate|g' files
# Then test each subsystem
git add HaiberDyn/Substrate/
git commit -m "fix: update import paths after migration"
git push origin main
```

**Commit 6: Deprecation marker (optional)**
```bash
# Create marker file in old location
echo "# DEPRECATED - See HaiberDyn/Substrate/ for active code" > HaiberDyn_Substrate/README_DEPRECATED.md
git add HaiberDyn_Substrate/README_DEPRECATED.md
git rm -r HaiberDyn_Substrate/echo_*
git rm -r HaiberDyn_Substrate/agent_task_system
git rm -r HaiberDyn_Substrate/pipes
git rm -r HaiberDyn_Substrate/scripts
git rm -r HaiberDyn_Substrate/deployments
git rm -r HaiberDyn_Substrate/tests
git rm -r HaiberDyn_Substrate/task_system
git commit -m "refactor: deprecate HaiberDyn_Substrate, code moved to HaiberDyn/Substrate"
git push origin main
```

---

## SECTION 2: STORAGE INFRASTRUCTURE SETUP PLAN

### Phase 1: Local Persistent Storage (Short term - hours 0-2)

**What's Being Done:**
- Create local storage directories for Operational Data
- Prepare structure for Polaris, batch definitions, caching

**Files to Create:**

**Commit 7: Create storage directories**
```bash
# Create directories
mkdir -p HaiberDyn/Operational_Data/polaris/{batch_definitions,conversions,cache,admin_config}

# Create README explaining structure
cat > HaiberDyn/Operational_Data/polaris/README.md << 'EOF'
# Polaris Operational Data

## Structure
- **batch_definitions/** - Incoming task definitions from Tasker
- **conversions/** - Polaris processing output (converted tasks)
- **cache/** - Working files during execution
- **admin_config/** - Cloud credentials (encrypted with Confetti)

## Persistence
This directory is on `/mnt/c/HaiberDyn-Local/` which is a persistent mount.

## Backup
Files here are encrypted with Confetti key (stored in Vaultwarden) and backed up to:
- OneDrive: `confetti_part_a/`
- Google Drive: `confetti_part_b/`

**NOTE:** Neither part alone is usable. Both required for decryption.
EOF

git add HaiberDyn/Operational_Data/
git commit -m "feat: create Operational_Data/polaris storage structure"
git push origin main
```

### Phase 2: Vaultwarden Key Management (Hours 2-4)

**What's Being Done:**
- Vaultwarden is running on port 8888 (needs migration to port 6000 later)
- Will store Confetti encryption key
- Will store cloud credentials

**Key Infrastructure Files:**

**Commit 8: Create Vaultwarden integration module**
```bash
# Create: HaiberDyn/Substrate/Admin/vaultwarden_client.py
cat > HaiberDyn/Substrate/Admin/vaultwarden_client.py << 'EOF'
"""
Vaultwarden HTTP API Client

Manages secrets (encryption keys, cloud credentials) in local Vaultwarden vault.
Currently: port 8888
TODO: After migration, update to port 6000
"""

import requests
import json
from typing import Optional, Dict

class VaultwardenClient:
    def __init__(self, base_url: str = "http://localhost:8888"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def store_secret(self, name: str, value: str, notes: str = "") -> bool:
        """Store a secret in Vaultwarden vault"""
        # Implementation will use Vaultwarden HTTP API
        pass
    
    def retrieve_secret(self, name: str) -> Optional[str]:
        """Retrieve a secret from Vaultwarden vault"""
        # Implementation will use Vaultwarden HTTP API
        pass
    
    def list_secrets(self) -> Dict[str, str]:
        """List all stored secrets"""
        # Implementation will use Vaultwarden HTTP API
        pass

# TODO: Document Vaultwarden API endpoints being used
EOF

git add HaiberDyn/Substrate/Admin/vaultwarden_client.py
git commit -m "feat: add Vaultwarden HTTP API client for key management"
git push origin main
```

### Phase 3: Confetti Key Generation & Storage (Hours 4-5)

**What's Being Done:**
- Generate Confetti encryption key (256-bit)
- Store in Vaultwarden (NOT in git, NOT in environment variables)
- Prepare for backup encryption

**Commit 9: Create Confetti integration**
```bash
# Create: HaiberDyn/Substrate/Admin/confetti_manager.py
cat > HaiberDyn/Substrate/Admin/confetti_manager.py << 'EOF'
"""
Confetti Encryption Key Manager

Generates and manages 256-bit encryption key for backup splitting.
Key is stored in Vaultwarden, never committed to git.
"""

import os
import secrets
from vaultwarden_client import VaultwardenClient

class ConfettiManager:
    VAULT_KEY_NAME = "CONFETTI_ENCRYPTION_KEY"
    
    def __init__(self, vaultwarden: VaultwardenClient):
        self.vault = vaultwarden
    
    def generate_key(self) -> str:
        """Generate 256-bit encryption key (64 hex chars)"""
        key_bytes = secrets.token_bytes(32)  # 256 bits
        key_hex = key_bytes.hex()
        return key_hex
    
    def store_key(self, key: str) -> bool:
        """Store key in Vaultwarden (encrypted at rest)"""
        return self.vault.store_secret(
            name=self.VAULT_KEY_NAME,
            value=key,
            notes="Confetti encryption key for backup splitting. DO NOT SHARE."
        )
    
    def get_key(self) -> str:
        """Retrieve key from Vaultwarden"""
        key = self.vault.retrieve_secret(self.VAULT_KEY_NAME)
        if not key:
            raise Exception("Confetti key not found in Vaultwarden")
        return key
    
    def ensure_key_exists(self) -> str:
        """Get existing key or generate + store new one"""
        existing = self.vault.retrieve_secret(self.VAULT_KEY_NAME)
        if existing:
            return existing
        
        # Generate new key
        new_key = self.generate_key()
        self.store_key(new_key)
        return new_key

# TODO: Implement Confetti.split() and Confetti.restore() wrappers
EOF

git add HaiberDyn/Substrate/Admin/confetti_manager.py
git commit -m "feat: add Confetti key generation and Vaultwarden storage"
git push origin main
```

### Phase 4: Cloud Storage Integration (Hours 5-12)

**What's Being Done:**
- Prepare OneDrive backup path (already mounted)
- Prepare Google Drive API integration (not filesystem mount)
- Create backup/restore workflow

**Commit 10: Create backup manager**
```bash
# Create: HaiberDyn/Substrate/Admin/backup_manager.py
cat > HaiberDyn/Substrate/Admin/backup_manager.py << 'EOF'
"""
Backup Manager - Handles Confetti encryption and cloud split

Architecture:
1. Encrypts data with Confetti key
2. Splits ciphertext into 2 parts
3. Uploads Part A to OneDrive
4. Uploads Part B to Google Drive
5. Neither part alone is usable

Key points:
- Key stays in Vaultwarden (not in cloud)
- Encryption/decryption happens locally
- Cloud parts are just secure storage
"""

import json
import os
from pathlib import Path
from confetti_manager import ConfettiManager
from vaultwarden_client import VaultwardenClient

class BackupManager:
    ONEDRIVE_PATH = Path("/mnt/c/Users/cmast/OneDrive/HaiberDyn/confetti_part_a")
    GOOGLEDRIVE_PATH = Path("/mnt/c/Users/cmast/GoogleDrive/HaiberDyn/confetti_part_b")
    
    def __init__(self, confetti_mgr: ConfettiManager):
        self.confetti = confetti_mgr
    
    def create_backup(self, data: dict) -> bool:
        """
        Encrypt data and split between OneDrive and Google Drive
        
        Args:
            data: Dictionary to backup (will be JSON serialized)
        
        Returns:
            True if both parts uploaded successfully
        """
        # 1. Get Confetti key from Vaultwarden
        key = self.confetti.get_key()
        
        # 2. Serialize data
        plaintext = json.dumps(data, indent=2).encode()
        
        # 3. Encrypt with Confetti
        # TODO: Call /ConfettiEncryption/confetti_encryption.py
        # ciphertext = confetti.encrypt(plaintext, key)
        
        # 4. Split ciphertext
        # TODO: Implement bit-splitting logic
        # part_a = split_part_a(ciphertext)
        # part_b = split_part_b(ciphertext)
        
        # 5. Upload to OneDrive
        # TODO: Write part_a to ONEDRIVE_PATH
        
        # 6. Upload to Google Drive
        # TODO: Write part_b to GOOGLEDRIVE_PATH
        
        return True  # Placeholder
    
    def restore_backup(self) -> dict:
        """
        Retrieve and decrypt backup from cloud splits
        
        Returns:
            Decrypted data dictionary
        """
        # 1. Get Confetti key from Vaultwarden
        key = self.confetti.get_key()
        
        # 2. Read Part A from OneDrive
        # TODO: Read from ONEDRIVE_PATH
        
        # 3. Read Part B from Google Drive
        # TODO: Read from GOOGLEDRIVE_PATH
        
        # 4. Combine parts
        # TODO: Combine part_a + part_b → ciphertext
        
        # 5. Decrypt with Confetti
        # TODO: Call /ConfettiEncryption/confetti_encryption.py
        # plaintext = confetti.decrypt(ciphertext, key)
        
        # 6. Return as dictionary
        # TODO: Parse JSON from plaintext
        
        return {}  # Placeholder

# TODO: Implement actual Confetti encryption
# TODO: Implement OneDrive write/read
# TODO: Implement Google Drive API write/read
EOF

git add HaiberDyn/Substrate/Admin/backup_manager.py
git commit -m "feat: add backup manager for Confetti + cloud split backup"
git push origin main
```

### Phase 5: Admin UI Update (Hours 12-18)

**What's Being Done:**
- Extend existing Admin UI to configure cloud credentials
- Add UI for testing backup/restore
- Prepare for Vaultwarden key management

**Commit 11: Add Admin UI endpoints for backup config**
```bash
# Update: HaiberDyn/Substrate/Admin/app.py (existing Flask app)
# Add new endpoints:
# POST /api/admin/backup/configure - Save cloud credentials
# POST /api/admin/backup/test - Test backup/restore
# GET  /api/admin/backup/status - Check backup status

# This is a larger change, so we commit just the endpoint skeleton first
# Then add implementations incrementally

git add HaiberDyn/Substrate/Admin/app.py
git commit -m "feat: add admin API endpoints for backup configuration"
git push origin main
```

---

## SECTION 3: INTEGRATION POINTS

### How Everything Connects

```
Tasker (existing)
    ↓ produces task definitions
HaiberDyn/Operational_Data/polaris/batch_definitions/
    ↓ Polaris processes them
HaiberDyn/Operational_Data/polaris/conversions/
    ↓ Results stored locally
HaiberDyn/Substrate/Admin (via BackupManager)
    ↓ encrypts with key from Vaultwarden
HaiberDyn/Substrate/Admin (via ConfettiManager)
    ↓ splits encrypted data
    ↓
OneDrive (Part A)                Google Drive (Part B)
/mnt/c/Users/cmast/OneDrive/     /mnt/c/Users/cmast/GoogleDrive/
HaiberDyn/confetti_part_a/       HaiberDyn/confetti_part_b/
```

### What Vaultwarden Stores
- Confetti encryption key (256-bit hex)
- OneDrive credentials (username/password)
- Google Drive OAuth token
- Admin panel credentials

### What Never Goes to Cloud
- Confetti encryption key (stays in Vaultwarden)
- Plaintext data (encrypted before cloud)
- Admin credentials (stay in Vaultwarden)

---

## SECTION 4: COMMIT STRATEGY

**Why small commits?**
- Easy to revert if something breaks
- Clear audit trail of what changed
- Offsite backup (GitHub) after every change
- Avoids the "200+ changes" disaster

**When to commit:**
- After each subsystem migration
- After each new feature added
- After tests pass
- After imports/paths verified

**Commit frequency:**
- Every 15-30 minutes of work
- Push immediately after commit
- Rebase rarely (linear history preferred)

**Before starting:**
```bash
# Verify current status
git status  # Should be clean
git log --oneline -5  # Verify last commits

# Then start migrating
# After each subsystem: git add, commit, push
# Repeat until all migrated
```

---

## SECTION 5: DEPENDENCIES & ASSUMPTIONS

### What Already Exists
- ✅ Vaultwarden (port 8888, running)
- ✅ OneDrive mounted at `/mnt/c/Users/cmast/OneDrive/`
- ✅ `/ConfettiEncryption/confetti_encryption.py` (encryption tool)
- ✅ `/HaiberDyn_Substrate/` (source of working code)
- ✅ Git repository (with remote at GitHub)

### What We're Creating
- 📁 `/HaiberDyn/Substrate/` structure (complete migration)
- 📁 `/HaiberDyn/Operational_Data/` (local storage)
- 🔑 Vaultwarden key management integration
- 🌐 Google Drive API integration (TODO)
- 🔄 Backup/restore workflow (TODO)

### What Needs Later
- 🔌 Vaultwarden port migration (8888 → 6000)
- 🔌 Bitwarden Cloud setup (offsite backup for Vaultwarden)
- 🌐 Google Drive API OAuth setup
- 📊 Admin UI cloud configuration UI (forms for creds)

---

## SECTION 6: SUCCESS CRITERIA



<!-- BLOCK_SEPARATOR -->

# After Migration Complete

> **TAGS**: technical_architecture/implementation (1.00), operations/testing (0.30), logic_flows/deployment (0.20)

> **TYPE**: detail

### After Migration Complete
- ✅ All code from `HaiberDyn_Substrate/` in `HaiberDyn/Substrate/`
- ✅ No "echo_" prefixes remaining
- ✅ All imports updated
- ✅ Subsystems tested independently
- ✅ HaiberDyn_Substrate marked as deprecated
- ✅ 10-12 small commits + pushes (not one giant commit)

### After Storage Setup Complete
- ✅ `/HaiberDyn/Operational_Data/polaris/` directories created
- ✅ Vaultwarden integration working
- ✅ Confetti key generated + stored in Vaultwarden
- ✅ Backup manager skeleton ready
- ✅ Admin UI extensible for future cloud config
- ✅ Google Drive API integration planned (not implemented yet)

---

## NEXT ACTIONS

1. **Confirm**: You're ready for incremental commits?
2. **Start**: Commit 1 - Migrate Admin subsystem
3. **Review**: Each subsystem works after migration
4. **Continue**: Next commits (Agent, Memory, support systems)
5. **Deprecate**: Mark old location as deprecated
6. **Build**: Storage infrastructure (commits 7-11)

Ready to proceed? Let me know and I'll start with Commit 1.

---

**Document Location**: `MIGRATION_AND_STORAGE_PLAN.md`  
**Status**: Saved to git, ready for action on your approval.

