<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/CHANGELOG.md
PROCESSED: 2026-01-17T04:30:17.382107
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), security/implementation (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Changelog

## Version 2.1.0 - December 16, 2025

### Major Improvements

#### 1. **Whoosh Schema Refactoring** ✨
- **Changed**: Key field type from `ID` → `KEYWORD` for exact-match lookup
- **Added**: Document reference fields (`doc_id`, `doc_path`, `agent_id`) for RAG integration
- **Benefit**: O(1) exact key lookups, eliminates Whoosh parser issues with special characters
- **Files**:
  - `Echo_Memory/memory/indexer.py` - New schema with KEYWORD field type
  - `Echo_Memory/memory/client.py` - New `key_exists()` method for fast lookups
  - `Pipes/echo_memory_filter.py` - Optimized first-time user detection

#### 2. **Query Sanitization** 🔧
- **Fixed**: Whoosh parser failures with natural language queries containing punctuation
- **Implementation**: Regex removes all Whoosh syntax characters: `? * ~ ^ : " ' ( ) [ ] { } , ; !`
- **Result**: Queries like "Hi do you know my name?" now work correctly
- **File**: `Echo_Memory/memory/indexer.py` (lines 189-191)

#### 3. **Multi-Word Name Extraction** 👤
- **Fixed**: Single-word name extraction (e.g., "David" but not "David Johnson")
- **Updated**: Regex pattern from `([A-Z][a-z]+)` → `([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)`
- **Benefit**: Captures full names with multiple words
- **File**: `Pipes/echo_memory_filter.py` (lines 206-216)

#### 4. **User-Scoped Memory** 🔐
- **Implemented**: Memory namespace by user ID: `user:<user_id>:key`
- **Benefit**: Data isolation - "David" from user-123 doesn't conflict with "David" from user-456
- **Files**:
  - `Pipes/echo_memory_filter.py` - `store_memory()` prefixes keys, `search_memory()` filters results
  - User profile extraction from WebUI user object (id, email, name)

#### 5. **First-Time User Onboarding** 👋
- **Implemented**: Automatic detection of new users via memory lookup
- **Feature**: Inject friendly onboarding message asking user to introduce themselves
- **Flow**: Auto-parse user's response and store facts as initial profile
- **File**: `Pipes/echo_memory_filter.py` - `_is_first_time_user()` method
- **Performance**: Uses fast KEYWORD exact-match lookup instead of semantic search

#### 6. **Admin UI Bug Fixes** 🐛
- **Fixed**: "Unknown" labels appearing on all memories in dashboard
  - Root cause: Attempted to extract agent IDs from non-agent-scoped keys
  - Fix: Conditional rendering - only show agent label if agent ID exists
  - File: `Echo_Admin/static/js/memories.js` (lines 85-96)

- **Fixed**: Memory editing corrupting data (saved metadata + value instead of just value)
  - Root cause: Storing entire formatted display text with metadata
  - Fix: Value extraction logic strips metadata before storing
  - File: `Echo_Admin/static/js/memories.js` (lines 308-320)

#### 7. **Version Indicator for Cache Busting** 📦
- **Added**: Version timestamp to admin UI footer ("2025-12-16 15:35")
- **Benefit**: Users can verify new code is deployed without clearing browser cache
- **File**: `Echo_Admin/templates/memories.html`

#### 8. **Docker Network Configuration** 🐳
- **Fixed**: Echo Memory container network isolation issue
- **Root cause**: Memory container created on bridge network instead of echo_echo-network
- **Fix**: Recreated container on correct network with explicit network specification
- **Benefit**: Internal container communication now works reliably

### Technical Details

#### New Fields in Whoosh Index
```python
key=KEYWORD(stored=True, unique=True)    # Exact-match lookup (O(1))
value=TEXT(stored=False)                 # Semantic search
doc_id=STORED()                          # Reference to linked document
doc_path=STORED()                        # Document source path
agent_id=STORED()                        # Agent scope
```

#### Key Extraction Patterns
- **Name**: `([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)`
- **Email**: `[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}`
- **Role/Title**: Keywords like "engineer", "manager", "designer" with context
- **Importance scoring**: Semantic similarity to importance templates

#### User Scope Format
All user memories stored with prefix: `user:{user_id}:{key}`
Examples:
- `user:123:name` → "David Johnson"
- `user:123:email` → "david@example.com"
- `user:123:role` → "Software Engineer"

### Performance Improvements

| Operation | Before | After | Method |
|-----------|--------|-------|--------|
| First-time user check | Semantic search | KEYWORD exact match | O(n) → O(1) |
| Key existence check | Search API | Fast lookup | Optimized |
| Special char queries | Failed (parser error) | Works correctly | Sanitization regex |

### Backward Compatibility

⚠️ **Note**: Whoosh index schema changed. Index will be rebuilt automatically on first access with new schema.
- Existing memories data in storage remains intact (JSON files)
- Search functionality continues to work during rebuild
- No user data loss

### Testing Recommendations

1. **User Isolation**: Test with multiple users to verify memory doesn't cross-pollinate
2. **Onboarding**: Send first message as new user, verify greeting appears and response is stored
3. **Special Characters**: Test queries with punctuation: "What's my name?", "Hi, do you remember me?"
4. **Admin Dashboard**: Edit memories and verify stored values are clean (no metadata)
5. **Key Lookups**: Check `/api/v1/exists` endpoint returns fast results

### Files Modified

**Core Logic:**
- `Pipes/echo_memory_filter.py` - User scoping, fact extraction, onboarding
- `Echo_Memory/memory/indexer.py` - Whoosh schema, sanitization, exact lookup
- `Echo_Memory/memory/client.py` - Fast key existence check

**UI/Admin:**
- `Echo_Admin/static/js/memories.js` - Label rendering, edit corruption fix
- `Echo_Admin/templates/memories.html` - Version indicator

**Configuration:**
- `docker-compose.yml` - Network configuration for echo-memory service

### Known Limitations

- Stop words filtered by Stemming Analyzer (expected behavior, doesn't affect user memory)
- Memory overwriting without merge logic (overwrites if same key)
- No version history/conflict detection (can be added in future)

### Future Roadmap

- 📄 **Document RAG Integration**: Upload HaiberDyn folder for full context awareness
- 🔀 **Memory Merge Logic**: Intelligent handling of conflicting memories
- 📊 **Memory Versioning**: Track changes and maintain history
- 🎯 **Relationship Detection**: Link related memories and documents
- 🤖 **Autonomous Profile Building**: Automatically gather more profile data

---

## Testing Infrastructure

### Comprehensive Test Suite
Created `tests/test_comprehensive_suite.py` - Production-ready testing with 10 test scenarios:
- **Basic Operations**: Store, recall, delete, key checking
- **Special Characters**: Whoosh sanitization validation
- **User Scoping**: Multi-user memory isolation
- **Multi-Word Names**: Full name extraction support
- **First-Time User**: Onboarding detection
- **Document References**: RAG integration readiness
- **Echo Context**: Agent knowledge seeding from HaiberDyn docs
- **Data Preservation**: Non-destructive test runs
- **Iris Scaffolding**: Future AI partner setup
- **Complete Documentation**: [TESTING_GUIDE.md](tests/TESTING_GUIDE.md)

**Current Status**: 94.6% pass rate (35/37 tests)
**Key Features**:
- ✅ Non-destructive (doesn't wipe existing memories)
- ✅ Loads actual HaiberDyn business documents
- ✅ Seeds both Echo and Iris agents
- ✅ JSON result reporting
- ✅ Comprehensive logging

Run with: `python3 tests/test_comprehensive_suite.py`

---

