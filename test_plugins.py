import pytest

from app.plugins.task_plan import run as run_task_plan
from app.plugins.text_stats import run as run_text_stats


def test_text_stats_counts_words_and_characters():
    result = run_text_stats({"text": "hello cloud pilot"})
    assert result["words"] == 3
    assert result["characters"] == 17


def test_text_stats_rejects_empty_text():
    with pytest.raises(ValueError):
        run_text_stats({"text": "  "})


def test_task_plan_returns_steps():
    result = run_task_plan({"task": "Build a dashboard"})
    assert result["task"] == "Build a dashboard"
    assert len(result["steps"]) == 4
