# ADHD Task Router Timer CLI

A Python CLI that helps prioritize and route ADHD-friendly tasks based on energy level, available time, and mood. Gentle timer with optional local LLM task breakdown.

## Usage

```bash
# Install
pip install -e .

# Run the CLI
adhd-task-router

# Run with Ollama endpoint
adhd-task-router --endpoint http://localhost:11434 --model llama3

# Quick start - prioritize tasks for 30 minutes
adhd-task-router --time 30 --energy medium
```

## Features

- Prioritize tasks based on energy level, available time, and mood
- Gentle timer with configurable duration
- Optional local LLM task breakdown via OpenAI-compatible endpoints (Ollama, etc.)
- Configurable endpoints for different LLM providers
- ADHD-friendly micro-step breakdown for overwhelming tasks

## Configuration

Copy `.env.example` to `.env` and configure your preferences:

```
ENDPOINT=http://localhost:11434
MODEL=llama3
DEFAULT_ENERGY=medium
DEFAULT_TIME=60
MOOD=balanced
```