"""Local LLM task breakdown for ADHD-friendly micro-steps."""

import json
import subprocess
from typing import List, Optional


def _call_llm(endpoint: str, model: str, prompt: str) -> Optional[List[str]]:
    """Call a local LLM via OpenAI-compatible endpoint.

    Args:
        endpoint: OpenAI-compatible endpoint URL
        model: Model name
        prompt: Prompt to send to the LLM

    Returns:
        List of task steps, or None if the call fails
    """
    try:
        result = subprocess.run(
            ["ollama", "run", model],
            input=prompt,
            capture_output=True,
            text=True,
            timeout=30,
        )
        if result.returncode == 0:
            response = result.stdout.strip()
            # Parse the response as a JSON list or extract lines
            if response.startswith("["):
                return json.loads(response)
            # Try splitting by newlines and filtering empty lines
            lines = [line.strip() for line in response.split("\n") if line.strip()]
            if lines:
                return lines
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    return None


def break_down_task(
    task_description: str,
    endpoint: str = "http://localhost:11434",
    model: str = "llama3",
) -> List[str]:
    """Break down a task into ADHD-friendly micro-steps using a local LLM.

    Args:
        task_description: The task to break down
        endpoint: OpenAI-compatible endpoint URL
        model: Model name for LLM

    Returns:
        List of micro-steps for task completion
    """
    prompt = f"""Break down the following task into 3-5 small, manageable steps 
that are easy to start for someone with ADHD. Each step should take 5-15 minutes 
and be specifically actionable. Return as a JSON array of strings.

Task: {task_description}"""

    steps = _call_llm(endpoint, model, prompt)
    if steps and isinstance(steps, list) and len(steps) >= 3:
        return steps

    # Fallback: basic breakdown if LLM unavailable
    return _fallback_breakdown(task_description)


def _fallback_breakdown(task_description: str) -> List[str]:
    """Provide a basic task breakdown without LLM."""

    if not task_description:
        return ["Review pending tasks", "Choose one priority", "Work for 25 minutes"]

    # Simple heuristic-based breakdown
    task_lower = task_description.lower()

    if "write" in task_lower:
        return [
            f"Outline {task_description}",
            f"Write first section (15 min)",
            f"Take a 5-min break",
            f"Continue with next section",
        ]
    elif "email" in task_lower or "message" in task_lower:
        return [
            f"Draft the main point",
            f"Add greeting and closing",
            f"Review and send",
        ]
    elif "plan" in task_lower or "organize" in task_lower:
        return [
            f"List all components",
            f"Prioritize by importance",
            f"Start with first component",
        ]
    else:
        return [
            f"Understand the task: {task_description[:50]}",
            f"Identify first small step",
            f"Complete step in 15 minutes",
            f"Review and decide next step",
        ]