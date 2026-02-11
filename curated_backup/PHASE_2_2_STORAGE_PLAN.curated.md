<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/PHASE_2_2_STORAGE_PLAN.md
PROCESSED: 2026-01-17T04:30:17.496506
NOTE: Original source file may no longer exist at this location.
-->

# Phase 2.2: Substrate Storage Configuration Plan

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), state_management/integration (0.20)

> **TYPE**: ambiguous

# Phase 2.2: Substrate Storage Configuration Plan

**Status:** In Progress  
**Prerequisite:** Phase 2.1 ✅ Complete  
**Objective:** Set up cold storage backup system with cloud sync

---

## Overview

Phase 2.2 establishes the persistent storage layer that enables:
- Configuration data persistence
- Rolling transaction logs
- System state snapshots
- Multi-backend cloud sync (Google Drive, AWS S3, etc.)

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│         HaiberDyn System (ToolShed, Agents)             │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
        ┌──────────────────────────────┐
        │   Local Storage (Fast)       │
        │  - JSON/SQLite local cache   │
        │  - Rolling transaction log   │
        │  - System state snapshots    │
        └──────────────────┬───────────┘
                       │
                       ▼
        ┌──────────────────────────────┐
        │   Storage Abstraction Layer  │
        │  - Config schema validation  │
        │  - Transaction batching      │
        │  - Cloud adapter interface   │
        └──────────────────┬───────────┘
                       │
        ┌──────────────┴──────────────┐
        │                             │
        ▼                             ▼
   ┌─────────┐               ┌─────────────────┐
   │Google   │               │AWS S3 / Azure   │
   │Drive    │               │Storage          │
   └─────────┘               └─────────────────┘
```

---

## Implementation Tasks

### Task 1: Storage Schema Definition

Define configuration schema for cloud storage accounts:

```yaml
StorageAccountConfig:
  account_name: str (unique identifier)
  provider: str (google_drive, aws_s3, azure_blob)
  status: str (active, inactive, error)
  
  # Provider-specific credentials
  credentials:
    google_drive:
      service_account_json: str
      folder_id: str
    aws_s3:
      access_key_id: str
      secret_access_key: str
      bucket_name: str
      region: str
  
  # Sync configuration
  sync_config:
    enabled: bool
    frequency: str (realtime, hourly, daily)
    batch_size: int
    max_retries: int
  
  # Metadata
  created_at: datetime
  updated_at: datetime
  last_sync: datetime
  sync_status: str (idle, syncing, error)
```

### Task 2: Storage Backend Implementation

Implement local storage backend with cloud adapters:

**Files to create:**
- `storage/local_backend.py` - JSON/SQLite storage
- `storage/cloud_adapters.py` - Google Drive, S3, Azure adapters
- `storage/schema.py` - Data schema validation
- `storage/transaction_log.py` - Rolling transaction log
- `api/storage_config.py` - Admin API for storage configuration

### Task 3: Admin Configuration UI

Provide REST API for managing storage accounts:

**Endpoints:**
- `POST /api/storage/accounts` - Create storage account
- `GET /api/storage/accounts` - List accounts
- `GET /api/storage/accounts/{id}` - Get account details
- `PATCH /api/storage/accounts/{id}` - Update account
- `DELETE /api/storage/accounts/{id}` - Delete account
- `POST /api/storage/accounts/{id}/test` - Test connection
- `POST /api/storage/accounts/{id}/sync` - Trigger sync

### Task 4: Local Storage Implementation

Implement fast local storage with transaction logging:

```python
class LocalStorageBackend:
    """Fast local storage with JSON/SQLite backend."""
    
    def write(self, key: str, data: dict) -> TransactionRecord:
        """Fast local write, returns transaction ID."""
        # Write to local cache (JSON or SQLite)
        # Append to transaction log
        # Return transaction record
    
    def read(self, key: str) -> dict:
        """Read from local cache."""
        # Retrieve from cache
        # Return data
    
    def sync_to_cloud(self, account_id: str) -> SyncResult:
        """Sync pending transactions to cloud account."""
        # Batch pending transactions
        # Upload via cloud adapter
        # Mark as synced
```

### Task 5: Cloud Adapter Framework

Implement cloud storage adapters:

```python
class CloudStorageAdapter:
    """Base class for cloud storage adapters."""
    
    async def authenticate(self, credentials: dict) -> bool:
        """Authenticate with cloud provider."""
    
    async def upload(self, file_path: str, remote_path: str) -> str:
        """Upload file to cloud."""
    
    async def download(self, remote_path: str, local_path: str) -> bool:
        """Download file from cloud."""
    
    async def list_files(self, prefix: str) -> List[str]:
        """List files in cloud."""
```

**Implement:**
- `GoogleDriveAdapter` - Google Drive storage
- `S3Adapter` - AWS S3 storage
- `AzureBlobAdapter` - Azure Blob Storage (future)

### Task 6: Rolling Transaction Log

Implement transaction log for audit trail:

```python
class TransactionLog:
    """Rolling transaction log for audit trail."""
    
    def append(self, transaction: Transaction) -> str:
        """Append transaction to log, return transaction ID."""
    
    def get_pending_sync(self, account_id: str) -> List[Transaction]:
        """Get transactions pending sync to account."""
    
    def mark_synced(self, transaction_ids: List[str], account_id: str):
        """Mark transactions as synced to account."""
    
    def rotate_log(self):
        """Rotate to new log file when size limit reached."""
```

---

## Storage Data Types

### Configuration Data
- Storage account configurations
- System settings and policies
- Agent capability definitions
- Approval policies

### Transaction Log
- Tool execution records
- Elevation requests/approvals
- Agent state changes
- System governance events

### System State
- Current agent states
- Pending tasks
- Active sessions
- System health metrics

---

## Deliverables

### Phase 2.2a: Storage Schema & Local Backend (Week 1)
- ✅ Storage account schema definition
- ✅ Local storage backend implementation
- ✅ Transaction log system
- ✅ Basic REST API for account management

### Phase 2.2b: Cloud Integrations (Week 2)
- ✅ Google Drive adapter
- ✅ AWS S3 adapter
- ✅ Cloud sync coordination
- ✅ Error handling and retry logic

### Phase 2.2c: Admin UI & Testing (Week 3)
- ✅ Admin configuration API
- ✅ Test suite for storage operations
- ✅ Documentation

---

## Success Criteria

- [ ] Configuration data persists across restarts
- [ ] Cloud sync works with at least Google Drive
- [ ] Transaction log captures all significant events
- [ ] System state can be restored from backup
- [ ] Admin API allows managing storage accounts
- [ ] 99%+ sync success rate with proper error handling
- [ ] Performance: Local writes < 100ms, Cloud sync < 5s per batch

---

## Risk Assessment

| Risk | Mitigation |
|------|-----------|
| Cloud API rate limits | Batch transactions, implement backoff |
| Large backup files | Stream uploads, compress old logs |
| Credential security | Encrypt in transit and at rest |
| Sync conflicts | Timestamp-based reconciliation |
| Storage quota exceeded | Quota monitoring and alerting |

---

## Timeline

- **Phase 2.2a (Storage Schema):** 4-6 hours
- **Phase 2.2b (Cloud Integration):** 6-8 hours  
- **Phase 2.2c (Testing/Docs):** 4-6 hours
- **Total Phase 2.2:** ~14-20 hours

---

## Dependency Chain

```
Phase 2.2 → Phase 2.3 (Task Schema)
          ↓
        Phase 2.4 (Repository Cleanup)
          ↓
        Phase 2.5 (Orchestrator Setup)
          ↓
        Phase 2.6 (Revenue Features)
```

Next steps: Implement Phase 2.2a (Storage Schema & Local Backend)

