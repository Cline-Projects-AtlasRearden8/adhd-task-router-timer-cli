# ADHD Task Router Timer CLI

A Python CLI that helps prioritize and route ADHD-friendly tasks based on energy level, available time, and mood. Includes a gentle timer with optional local LLM task breakdown via OpenAI-compatible endpoints (Ollama, LM Studio, etc.).

## Copyright

**Copyright:** Credits: Asdale Dynamics, LLC. MIT License.

## Usage

```bash
# Install
pip install --break-system-packages .
# or in a virtual environment:
# python3 -m venv .venv
# source .venv/bin/activate
# pip install -e .

# Run the CLI
adhd-task-router

# Run with Ollama endpoint
adhd-task-router --endpoint http://localhost:11434 --model llama3

# Quick start - prioritize tasks for 30 minutes
adhd-task-router --time 30 --energy medium
```

## Features

- **Task prioritization** based on energy level, available time, and mood
- **Gentle timer** with configurable duration and energy-aware time adjustment
- **Optional local LLM task breakdown** via OpenAI-compatible endpoints (Ollama, LM Studio, etc.)
- **ADHD-friendly micro-step breakdown** for overwhelming tasks when LLM is unavailable
- **Configurable endpoints** for different LLM providers
- **Energy multiplier system**: low (0.7x), medium (1.0x), high (1.5x)
- **Mood adjustment system**: low (-0.2), balanced (0.0), high (+0.3)

## Configuration

Copy `.env.example` to `.env` and configure your preferences. A `.env` file is created automatically on first run:

```
ENDPOINT=http://localhost:11434
MODEL=llama3
DEFAULT_ENERGY=medium
DEFAULT_TIME=60
MOOD=balanced
```

### Environment Variables

| Variable | Default | Description |
|---|---|---|
| `ENDPOINT` | `http://localhost:11434` | OpenAI-compatible endpoint URL |
| `MODEL` | `llama3` | Model name for LLM breakdown |
| `DEFAULT_ENERGY` | `medium` | Default energy level (low/medium/high) |
| `DEFAULT_TIME` | `60` | Default available time in minutes |
| `MOOD` | `balanced` | Default mood state (low/balanced/high) |

## CLI Options

```
--time TIME           Available time in minutes (default: 60)
--energy {low,medium,high}  Energy level (default: medium)
--mood {low,balanced,high}  Mood state (default: balanced)
--endpoint ENDPOINT   OpenAI-compatible endpoint URL (default: http://localhost:11434)
--model MODEL         Model name for LLM breakdown (default: llama3)
--task TASK         Specific task description (optional)
--help              Show this help message and exit


## How It Works

1. **Energy adjustment**: Available time is multiplied by an energy factor (low: 0.7x, medium: 1.0x, high: 1.5x)
2. **Mood adjustment**: The energy-adjusted time is further adjusted by mood (low: -0.2, balanced: 0.0, high: +0.3)
3. **Task breakdown**: If a task description is provided, it's broken down into 3-5 micro-steps via LLM, or a heuristic-based fallback
4. **Priority listing**: Tasks are displayed in priority order with timer guidance



## Running Tests

```bash
python3 -m pytest tests/ -v
# All 6 tests pass


## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
