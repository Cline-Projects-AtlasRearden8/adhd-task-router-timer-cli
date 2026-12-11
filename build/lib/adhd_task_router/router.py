"""Core routing logic for ADHD-friendly task prioritization."""

from typing import List, Optional
from .llm import break_down_task


def prioritize_tasks(
    available_time_minutes: int,
    energy_level: str,
    mood: str,
    endpoint: str = "http://localhost:11434",
    model: str = "llama3",
    task_description: Optional[str] = None,
) -> str:
    """Prioritize tasks based on energy, time, and mood.

    Args:
        available_time_minutes: Available time in minutes
        energy_level: "low", "medium", or "high"
        mood: "low", "balanced", or "high"
        endpoint: OpenAI-compatible endpoint URL
        model: Model name for LLM breakdown
        task_description: Optional specific task description

    Returns:
        Prioritized task list with timer guidance
    """
    # Build energy-adjusted task priority
    energy_multiplier = {"low": 0.7, "medium": 1.0, "high": 1.5}[energy_level]
    mood_adjustment = {"low": -0.2, "balanced": 0.0, "high": 0.3}[mood]

    time_limit = available_time_minutes * energy_multiplier * (1 + mood_adjustment)

    # If task description provided, break it down
    if task_description:
        breakdown = break_down_task(task_description, endpoint, model)
    else:
        breakdown = ["Review and prioritize pending tasks"]

    # Generate priority-ordered list
    priority_lines = [
        f"ADHD Task Router Timer",
        f"",
        f"Configuration:",
        f"  • Available time: {available_time_minutes} minutes",
        f"  • Energy level: {energy_level} (x{energy_multiplier}x)",
        f"  • Mood: {mood} (adjustment: {mood_adjustment:+.1f})",
        f"  • Effective time limit: {int(time_limit)} minutes",
        f"  • LLM endpoint: {endpoint}",
        f"  • Model: {model}",
        f"",
        f"Priority Tasks:",
    ]

    for i, task in enumerate(breakdown, 1):
        priority_lines.append(f"  {i}. {task}")

    priority_lines.extend([
        f"",
        f"Timer: {available_time_minutes} minute session",
        f"Focus on the top priority task first.",
        f"Adjust energy assessment as needed.",
    ])

    return "\n".join(priority_lines)
