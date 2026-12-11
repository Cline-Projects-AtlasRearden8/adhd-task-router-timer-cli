# STATUS: ADHD Task Router Timer CLI

## What was built

A Python CLI tool that helps prioritize and route ADHD-friendly tasks based on energy level, available time, and mood. Includes:

- **Core CLI** (`adhd-task-router` command) with options for `--time`, `--energy`, `--mood`, `--endpoint`, `--model`, and `--task`
- **Router logic** that adjusts task priority based on energy multiplier and mood adjustment
- **LLM task breakdown** via local OpenAI-compatible endpoints (Ollama supported)
- **Fallback task breakdown** for common task types (writing, emailing, planning) when LLM is unavailable
- **6 pytest tests** covering basic prioritization, energy levels, mood adjustment, and edge cases
- **Gentle timer** with configurable duration and energy-aware time adjustment
- **Configurable OpenAI-compatible endpoints** including Ollama

## How to run it

### Install

```bash
python3 -m pip install --break-system-packages .
# or in a virtual environment:
# python3 -m venv .venv
# source .venv/bin/activate
# pip install -e .
```

### Basic usage

```bash
adhd-task-router
```

### With specific parameters

```bash
# Prioritize tasks for 30 minutes with medium energy
adhd-task-router --time 30 --energy medium

# High energy, high mood, code a feature
adhd-task-router --energy high --mood high --task "Code a new feature" --time 90

# Use Ollama endpoint
adhd-task-router --endpoint http://localhost:11434 --model llama3 --task "Write project proposal" --time 60
```

### Configuration

Copy `.env.example` to `.env` (created automatically on first run):

```
ENDPOINT=http://localhost:11434
MODEL=llama3
DEFAULT_ENERGY=medium
DEFAULT_TIME=60
MOOD=balanced
```

### Run tests

```bash
python3 -m pytest tests/ -v
# All 6 tests pass
```

## Verification results

- ✅ All 6 pytest tests pass
- ✅ CLI help works (`adhd-task-router --help`)
- ✅ CLI executes with task breakdown (LLM fallback functional)
- ✅ Energy level adjustment works (low/medium/high multipliers)
- ✅ Mood adjustment works (low/balanced/high adjustments)
- ✅ MIT LICENSE file present with correct copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`
- ✅ README.md with Usage section and copy-paste commands
- ✅ Python package structure with pyproject.toml
- ✅ `adhd-task-router` entry point installed
- ✅ Package builds and installs successfully with pyproject.toml fixes

## Known gaps

- Local LLM (Ollama) must be running and have the model available for full LLM breakdown
- No persistent task database - tasks are generated per session
- No graphical interface - CLI only
- No mobile or web companion
- Task database/persistence not implemented
- Advanced mood tracking not integrated
- Pyproject.toml license/keywords format needed fixing for pip install