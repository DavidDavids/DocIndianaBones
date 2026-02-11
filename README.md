# DocIndianaBones 🏺

> *"It belongs in a museum!"* — But first, it needs to be excavated, classified, and deduplicated.

A document excavation and knowledge consolidation pipeline that transforms fragmented markdown documentation into an organized, deduplicated archive with full provenance tracking.

## Overview

DocIndianaBones processes large collections of markdown documents through a multi-stage pipeline:

1. **Compass** — Discover and catalog documents
2. **Excavator** — Extract logical content blocks
3. **Archeologist** — Classify with LLM-assisted learning
4. **Curator** — Write documents with rich metadata
5. **Archivist** — Deduplicate, organize, and archive

The pipeline is designed for knowledge preservation over speed, with features for:
- Semantic deduplication without losing unique information
- Vision/Detail separation for clear document organization
- Contradiction detection for conflicting information
- Learning from human feedback
- Checkpoint/resume for reliability

## Features

### 🔍 Intelligent Discovery (Compass)
- Keyword-based relevance scoring
- Hash-based duplicate detection
- Timestamp extraction (created/modified)
- Auto-approval for high-confidence files

### 📦 Smart Block Extraction (Excavator)
- Boundary detection (headers, code fences, list transitions)
- Size-aware splitting with backoff
- Preserves logical document structure

### 🏷️ LLM-Assisted Classification (Archeologist)
- 23 subsystems, 14 categories
- Vision/Detail type routing
- Few-shot learning from human decisions
- Review queue for ambiguous cases

### ✍️ Metadata-Rich Output (Curator)
- Proprietary headers with provenance
- Tag blocks with subsystem/category/weight
- Incremental writing with validation

### 🗄️ Semantic Archive (Archivist)
- Cosine similarity deduplication (configurable threshold)
- LLM-validated merge decisions
- Contradiction detection with review queue
- Narrative reordering for readability

## Installation

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.ai/) running locally
- Required Ollama models:
  ```bash
  ollama pull nomic-embed-text
  ollama pull qwen2.5:7b
  ```

### Setup

```bash
# Clone repository
git clone https://github.com/your-org/docindianabones.git
cd docindianabones

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 🐳 Docker Setup

The easiest way to run DocIndianaBones is via Docker Compose. This starts the backend, queue manager, and web UI.

1.  **Environment Setup**:
    ```bash
    # Create a working directory for DB storage and config
    mkdir -p ~/.dib_work
    export DIB_WORK_PATH=$HOME/.dib_work
    # Windows (PowerShell): $env:DIB_WORK_PATH="$HOME\.dib_work"
    ```

2.  **Run the Stack**:
    ```bash
    # Build and start the UI
    docker compose -f compose.docindianabones.yml --profile ui up --build
    ```

3.  **Access the UI**:
    Open `http://localhost:5000` in your browser.

> **Note**: This connects to Ollama running on your host machine by default. Ensure Ollama is running (`ollama serve`).


## Quick Start

### Full Pipeline

```bash
# Process all markdown files in a directory
python -m src.main /path/to/documents -o ./output

# With verbose logging
python -m src.main /path/to/documents -o ./output -v

# Resume from checkpoint after interruption
python -m src.main /path/to/documents -o ./output --resume

# Streaming mode (no memory accumulation - for large collections)
python -m src.main /path/to/documents -o ./output --streaming
```

### Human Review Interface

After pipeline completion, review queued items via the web UI:

```bash
# Start the review UI container
docker compose -f compose.docindianabones.yml --profile review up reviewer-ui

# Open in browser
open http://localhost:5050
```

The web interface provides:
- **Dashboard** — Overview of all queues with item counts
- **Classification Review** — Scrollable content preview with confidence scores
- **Dedup Review** — Side-by-side comparison with sync-scroll
- **Contradiction Review** — Conflict details with resolution suggestions

Actions available:
- `Keep` — Accept item as-is
- `Discard` — Exclude item from output
- `Merge` — Force merge (dedup queue only)
- `Skip` — Leave in queue for later
- `Keep All` / `Discard All` — Bulk actions

Keyboard shortcuts: `K` Keep, `D` Discard, `M` Merge, `S` Skip, `←/→` Navigate

Decisions are logged to `review_decisions.jsonl` for the learning loop.

#### CLI Review (Alternative)

```bash
# Review via CLI instead of web UI
python -m src.reviewer -o ./output --queue classification
python -m src.reviewer -o ./output --queue dedup
python -m src.reviewer -o ./output --queue contradiction
```

### Individual Stages

```bash
# Run only compass (discovery)
python -m src.main /path/to/documents --stage compass

# Run only excavator (after compass)
python -m src.main /path/to/documents --stage excavator

# Run only archivist (after curator)
python -m src.main /path/to/documents --stage archivist
```

### Module-Level CLI

Each module can also be run independently:

```bash
# Compass
python -m src.compass /path/to/documents -o ./compass_output

# Excavator
python -m src.excavator ./compass_output/manifest.json -o ./blocks

# Archeologist (classification only)
python -m src.archeologist ./blocks/all_blocks.json -o ./classified

# Curator
python -m src.curator ./classified_blocks.json -o ./curated

# Archivist
python -m src.archivist ./curated -o ./archive
```

## Configuration

### Command Line Options

```
usage: main.py [-h] [-o OUTPUT_DIR] [-s STAGE] [--resume] [--streaming]
               [--dedup-threshold THRESHOLD] [--relevance-threshold THRESHOLD]
               [--throttle-delay DELAY] [-v] [--dry-run]
               source_dir

positional arguments:
  source_dir            Directory containing source documents

optional arguments:
  -o, --output-dir      Output directory (default: docindianabones_output)
  -s, --stage           Run only specific stage
  --resume              Resume from last checkpoint
  --streaming           Use streaming mode (no memory accumulation)
  --dedup-threshold     Similarity threshold (default: 0.72)
  --relevance-threshold Minimum relevance score (default: 0.3)
  --throttle-delay      Delay between operations (default: 0.1s)
  -v, --verbose         Enable verbose logging
  --dry-run             Show configuration without executing
```

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OLLAMA_HOST` | Ollama server URL | `http://localhost:11434` |
| `OLLAMA_EMBED_MODEL` | Embedding model | `nomic-embed-text` |
| `OLLAMA_LLM_MODEL` | LLM model | `qwen2.5:7b` |
| `COMPASS_RELEVANCE_THRESHOLD` | Min relevance | `0.3` |
| `DEDUP_SIMILARITY_THRESHOLD` | Similarity threshold | `0.72` |
| `THROTTLE_IO_DELAY` | I/O throttle delay | `0.1` |
| `THROTTLE_API_DELAY` | API throttle delay | `0.5` |

### Configuration Files

**subsystems.txt** — Define your subsystems (one per line):
```
substrate
polaris
echo
memory
your_custom_subsystem
```

**categories.txt** — Define your categories (one per line):
```
philosophy
architecture
implementation
testing
documentation
```


## Model Selection & Performance

### Recommended Model: Llama 3.1 8B
The pipeline relies on **Structured Output** (JSON Enums) for classification. Extensive testing has confirmed that **Llama 3.1 8B** is the most reliable model for this task on consumer hardware (8GB+ VRAM).

### Known Issues with Other Models
- **Qwen 2.5/3 (4B-14B)**: Demonstrated a ~26% failure rate with the nested JSON schema used by the Archeologist stage. failures typically result in empty string responses or `Invalid format specifier` errors due to GBNF grammar conflicts.
- **Small Models (<7B)**: Generally lack the reasoning capability to simultaneously classify complex content AND adhere to strict JSON schemas.

### Hardware Requirements
- **VRAM**: Minimum 6GB (8GB recommended).
- **Llama 3.1 8B VRAM Usage**: ~4.9GB (Quantized).
- **Performance**: ~60 blocks/minute on RTX 4070.

## Architecture

### Pipeline Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                         Source Documents                        │
│                    (~900 markdown files)                        │
└─────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│  COMPASS: Discovery & Cataloging                                │
│  • Keyword scoring    • Hash dedup    • Timestamp extraction    │
└─────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼ manifest.json
┌─────────────────────────────────────────────────────────────────┐
│  EXCAVATOR: Block Extraction                                    │
│  • Boundary detection    • Size splitting    • Structure        │
└─────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼ all_blocks.json
┌─────────────────────────────────────────────────────────────────┐
│  ARCHEOLOGIST: Classification                                   │
│  • LLM classification    • Vision/Detail routing    • Learning  │
└─────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼ classified_blocks.json
┌─────────────────────────────────────────────────────────────────┐
│  CURATOR: Document Writing                                      │
│  • Provenance headers    • Tag blocks    • Validation           │
└─────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼ *.curated.md
┌─────────────────────────────────────────────────────────────────┐
│  ARCHIVIST: Archive Building                                    │
│  • Semantic dedup    • Contradiction detection    • Reordering  │
└─────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                        Final Archive                            │
│         subsystem/category/vision.md, detail.md                 │
└─────────────────────────────────────────────────────────────────┘
```

### Output Structure

```
output/
├── 1_compass/
│   ├── manifest.json         # Discovered files
│   └── compass_checkpoint.json
├── 2_excavator/
│   ├── all_blocks.json       # Extracted blocks
│   └── excavator_checkpoint.json
├── 3_archeologist/
│   ├── classified_blocks.json
│   ├── review_queue.json     # Needs human review
│   └── classification_examples.json  # Learning data
├── 4_curator/
│   └── *.curated.md          # Tagged documents
├── 5_archive/
│   ├── substrate/
│   │   ├── architecture/
│   │   │   ├── vision.md
│   │   │   └── detail.md
│   │   └── implementation/
│   │       └── detail.md
│   ├── polaris/
│   │   └── ...
│   └── contradiction_queue.json
├── pipeline_checkpoint.json
└── pipeline.log
```

## Deduplication Strategy

DocIndianaBones uses a hybrid deduplication approach:

### 1. Embedding Similarity (Fast Filter)
```python
similarity = cosine_similarity(embedding_a, embedding_b)
if similarity >= threshold:  # Default: 0.72
    # Candidate for merge
```

### 2. LLM Validation (Accurate Decision)
For each candidate pair, the LLM determines:
- **DISTINCT**: Different concepts, keep separate
- **EXPANSION**: One adds to the other, merge (newer wins)
- **REFINEMENT**: One clarifies the other, merge (newer wins)
- **CONTRADICTION**: Conflicts detected, queue for review

### 3. Union-Find (Transitive Closure)
Multiple related blocks are merged transitively:
```
A ~ B, B ~ C → A, B, C all merge together
```

## Vision vs Detail Classification

Content is automatically routed based on category:

| Auto-Vision | Auto-Detail | LLM Decides |
|-------------|-------------|-------------|
| philosophy | implementation | architecture |
| economics | integration | operations |
| governance | requirements | security |
| | testing | temporal |
| | deployment | documentation |
| | monitoring | |

## Learning Feedback Loop

The Archeologist learns from human decisions:

```python
# When you correct a classification
archeologist.learn_from_decision(
    block,
    subsystem="substrate",
    category="architecture",
    doc_type="vision"
)

# Future similar blocks will use this as few-shot example
```

Learning data is stored in `classification_examples.json` with embeddings for similarity matching.

## Checkpoint/Resume

All stages support checkpoint/resume for reliability:

```bash
# If pipeline is interrupted...
python -m src.main /path/to/docs -o ./output

# Resume from last checkpoint
python -m src.main /path/to/docs -o ./output --resume
```

Each stage creates a checkpoint file after completion. The pipeline will automatically resume from the last successful stage.

## Customization

### Adding Subsystems

Edit `subsystems.txt`:
```
# Core subsystems
substrate
polaris
echo
memory

# Your additions
my_new_subsystem
another_subsystem
```

### Adding Categories

Edit `categories.txt`:
```
# Knowledge types
philosophy
architecture
implementation

# Your additions
security_policies
compliance
```

### Custom Deduplication Threshold

```bash
# Higher threshold = fewer merges (more conservative)
python -m src.main /path/to/docs --dedup-threshold 0.85

# Lower threshold = more merges (more aggressive)
python -m src.main /path/to/docs --dedup-threshold 0.65
```

### Custom Relevance Keywords

Edit `src/config.py` and modify `DEFAULT_KEYWORDS`:
```python
DEFAULT_KEYWORDS = [
    "architecture", "design", "implementation",
    "your_domain_term", "another_term"
]
```

## API Reference

### Compass

```python
from src.compass import Compass
from src.config import CompassConfig

config = CompassConfig(
    source_directory="/path/to/docs",
    output_directory="./compass_output"
)
compass = Compass(config)
manifest = compass.run()
```

### Excavator

```python
from src.excavator import Excavator
from src.config import ExcavatorConfig

config = ExcavatorConfig(max_block_size=20480)
excavator = Excavator(config)
blocks = excavator.run(manifest_path)
```

### Archeologist

```python
from src.archeologist import Archeologist

archeologist = Archeologist()
result = archeologist.classify(block)
# result = {"subsystem": "...", "category": "...", "doc_type": "..."}
```

### Curator

```python
from src.curator import Curator

curator = Curator(output_dir=Path("./output"))
curator.write_document(Path("output.md"), blocks)
```

### Archivist

```python
from src.archivist import Archivist

archivist = Archivist(
    input_dir=Path("./curated"),
    output_dir=Path("./archive")
)
summary = archivist.run()
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

Copyright © 2025 HaiberDyn. All rights reserved.

## Acknowledgments

- Built for the HaiberDyn knowledge management system
- Inspired by the need to excavate valuable knowledge from documentation chaos
- Named after everyone's favorite archaeologist (who definitely would have used this if markdown existed in the 1930s)

---

**Built with partnership. Designed for understanding. Ready to excavate.**
