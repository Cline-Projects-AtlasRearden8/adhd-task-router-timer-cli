"""CLI entry point for ADHD Task Router Timer."""

import argparse
import sys
from .router import prioritize_tasks


def main():
    parser = argparse.ArgumentParser(
        description="Prioritize and route ADHD-friendly tasks based on energy level, "
                    "available time, and mood."
    )
    parser.add_argument(
        "--time",
        type=int,
        default=60,
        help="Available time in minutes (default: 60)",
    )
    parser.add_argument(
        "--energy",
        type=str,
        choices=["low", "medium", "high"],
        default="medium",
        help="Energy level (default: medium)",
    )
    parser.add_argument(
        "--mood",
        type=str,
        choices=["low", "balanced", "high"],
        default="balanced",
        help="Mood state (default: balanced)",
    )
    parser.add_argument(
        "--endpoint",
        type=str,
        default="http://localhost:11434",
        help="OpenAI-compatible endpoint URL (default: http://localhost:11434)",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="llama3",
        help="Model name for LLM breakdown (default: llama3)",
    )
    parser.add_argument(
        "--task",
        type=str,
        default=None,
        help="Specific task description (optional)",
    )
    args = parser.parse_args()

    try:
        result = prioritize_tasks(
            available_time_minutes=args.time,
            energy_level=args.energy,
            mood=args.mood,
            endpoint=args.endpoint,
            model=args.model,
            task_description=args.task,
        )
        print(result)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()