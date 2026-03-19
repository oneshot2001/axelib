# Axelib — CLAUDE.md

## Vault Memory
At session start, read these files in order:
1. [vault]/02-Projects/axelib/context.md
2. [vault]/02-Projects/axelib/decisions.md
3. [vault]/02-Projects/axelib/patterns.md
4. [vault]/02-Projects/axelib/bugs.md
5. [vault]/02-Projects/axelib/architecture.md
6. Last 3 files (by date) in [vault]/02-Projects/axelib/dev-log/

Vault root: ~/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian Second Brain

## Project Details

### Stack
Python 3.11+, aiohttp, pydantic v2, rich, pytest

### Build Commands
```bash
# Dev install
uv pip install -e ".[dev]"

# Test
pytest

# Type check
mypy axelib/

# Lint
ruff check axelib/ tests/
```

### Quality Gates
1. Tests pass (`pytest`)
2. Types verified (`mypy axelib/`)
3. Lint clean (`ruff check axelib/ tests/`)
4. Git: staged, committed, pushed

### Consumers
- e2ectl (edge-to-edge pairing CLI)
- tapctl (Scene Metadata streaming CLI)

### Rules
- Only add modules used by 2+ consumer tools
- Keep API surface minimal — no "just in case" exports
- Breaking changes require version bump and consumer test verification
