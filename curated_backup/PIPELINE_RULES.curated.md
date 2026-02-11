<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/pipes/PIPELINE_RULES.md
PROCESSED: 2026-01-17T04:30:18.495539
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), security/requirements (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Open WebUI Pipeline Requirements

## CRITICAL RULES - READ BEFORE EDITING PIPELINE

### Class Structure
1. **Class Name**: MUST be `Pipeline` (not `Function`, not anything else)
2. **Class must have**: `Valves` inner class that extends `BaseModel`

### Type and ID Rules
3. **Type**: Set `self.type = "manifold"` for multi-model pipelines
4. **ID**: 
   - ✅ ALLOWED: Alphanumeric characters only (a-z, A-Z, 0-9)
   - ❌ FORBIDDEN: Underscores, hyphens, spaces, special characters
   - Example: `self.id = "echomemory"` ✅
   - Example: `self.id = "echo_memory"` ❌
   - **BEST PRACTICE**: Don't set `self.id` at all - let Open WebUI auto-generate from filename

### Valves Configuration
5. **Field Descriptions**: Use `pydantic.Field()` for valve descriptions
6. **Default Values**: Always provide sensible defaults
7. **Types**: Use proper Python type hints with Optional for nullable fields

### Method Requirements
8. **Required Methods**:
   - `__init__(self)` - Initialize pipeline
   - `pipes(self) -> List[dict]` - Return available pipe endpoints (each with id, name, description)
   
9. **Optional Methods**:
   - `async def on_startup(self)` - Called when pipeline loads
   - `async def on_shutdown(self)` - Called when pipeline unloads
   - `def pipe(self, body: dict)` - Main execution method

### pipes() Method Rules
10. **Pipe IDs in pipes()**: 
    - ✅ ALLOWED: Alphanumeric only (echomemory, echomemory1, etc)
    - ❌ FORBIDDEN: echo_memory, echo-memory, echo.memory
    - Return format: `[{"id": "echomemory", "name": "Display Name", "description": "..."}]`

### Common Errors and Fixes

#### "Only alphanumeric characters and underscores are allowed in the id"
- **Problem**: Using hyphens or special characters in pipe ID
- **Fix**: Change `"id": "echo_memory"` to `"id": "echomemory"`

#### "No Function class found in the module"
- **Problem**: Class is not named `Pipeline`
- **Fix**: Rename class to `Pipeline`

#### Parse Errors
- **Problem**: Missing `#` in comments, syntax errors
- **Fix**: Run `python3 -m py_compile filename.py` to check syntax BEFORE deploying

### Syntax Checklist
11. **Comments**: All comments must start with `#`
12. **Indentation**: Use 4 spaces (not tabs)
13. **Return Statements**: Watch for corrupted returns like `retuheaders=` or `rn {`
14. **Exception Handling**: Always `except Exception as e:` (watch for typos like `Eheaders`)

### Testing Before Deploy
```bash
# Always test syntax before rebuilding container
curl -s http://localhost:5000/pipeline > /tmp/test.py
python3 -m py_compile /tmp/test.py
```

## Example Template

```python
"""
title: Your Pipeline Name
author: your-name
version: 1.0.0
"""

from typing import List, Optional, Union, Generator, Iterator
from pydantic import BaseModel, Field
import requests

class Pipeline:
    class Valves(BaseModel):
        MY_API_URL: str = Field(
            default="http://service:9000",
            description="API endpoint URL"
        )
        MY_API_KEY: Optional[str] = Field(
            default=None,
            description="Optional API key for authentication"
        )
        ENABLE_FEATURE: bool = Field(
            default=True,
            description="Enable some feature"
        )
    
    def __init__(self):
        self.type = "manifold"
        # Don't set self.id - let Open WebUI auto-generate
        self.name = "My Pipeline"
        self.valves = self.Valves()
    
    async def on_startup(self):
        """Called when pipeline loads"""
        print(f"Pipeline {self.name} started")
    
    async def on_shutdown(self):
        """Called when pipeline unloads"""
        pass
    
    def pipes(self) -> List[dict]:
        """Return available pipes - ID MUST be alphanumeric only"""
        return [
            {
                "id": "mypipe",  # NO underscores!
                "name": "My Pipe Display Name",
                "description": "What this pipe does"
            }
        ]
    
    def pipe(self, body: dict) -> Union[str, Generator, Iterator]:
        """Main execution - return None to pass through to LLM"""
        # Your logic here
        return None
```

## Deployment Checklist

- [ ] Syntax check passed
- [ ] No underscores in pipe IDs
- [ ] Class named `Pipeline`
- [ ] All comments have `#`
- [ ] Valves have Field() descriptions
- [ ] Test in Open WebUI before committing

## Reference Links
- Open WebUI Pipelines: https://github.com/open-webui/pipelines
- Examples: https://github.com/open-webui/pipelines/tree/main/examples

