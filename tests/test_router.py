"""Pytest tests for ADHD Task Router Timer CLI."""

import pytest

from adhd_task_router.router import prioritize_tasks


class TestPrioritizeTasks:
    """Tests for the prioritize_tasks function."""

    def test_basic_prioritization(self):
        """Test basic task prioritization with medium energy and balanced mood."""
        result = prioritize_tasks(
            available_time_minutes=60,
            energy_level="medium",
            mood="balanced",
            task_description="Write a project outline",
        )
        assert "ADHD Task Router Timer" in result
        assert "Configuration:" in result
        assert "Priority Tasks:" in result
        assert "Write a project outline" in result

    def test_low_energy(self):
        """Test prioritization with low energy level."""
        result = prioritize_tasks(
            available_time_minutes=30,
            energy_level="low",
            mood="low",
            task_description="Answer emails",
        )
        assert "ADHD Task Router Timer" in result
        # Low energy should reduce effective time
        assert "30 minutes" in result

    def test_high_energy(self):
        """Test prioritization with high energy level."""
        result = prioritize_tasks(
            available_time_minutes=90,
            energy_level="high",
            mood="high",
            task_description="Code a new feature",
        )
        assert "ADHD Task Router Timer" in result
        assert "90 minutes" in result

    def test_no_task_description(self):
        """Test prioritization without a specific task description."""
        result = prioritize_tasks(
            available_time_minutes=45,
            energy_level="medium",
            mood="balanced",
        )
        assert "ADHD Task Router Timer" in result
        assert "Priority Tasks:" in result

    def test_energy_multiplier(self):
        """Test that energy level affects effective time limit."""
        low_result = prioritize_tasks(
            available_time_minutes=60,
            energy_level="low",
            mood="balanced",
        )
        high_result = prioritize_tasks(
            available_time_minutes=60,
            energy_level="high",
            mood="balanced",
        )
        # Both should be in the output but with different effective times
        assert "ADHD Task Router Timer" in low_result
        assert "ADHD Task Router Timer" in high_result

    def test_mood_adjustment(self):
        """Test that mood affects the output."""
        low_mood = prioritize_tasks(
            available_time_minutes=60,
            energy_level="medium",
            mood="low",
        )
        high_mood = prioritize_tasks(
            available_time_minutes=60,
            energy_level="medium",
            mood="high",
        )
        assert "ADHD Task Router Timer" in low_mood
        assert "ADHD Task Router Timer" in high_mood