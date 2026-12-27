from app.plugins.task_plan import run as run_task_plan
from app.plugins.text_stats import run as run_text_stats

PLUGINS = {
    "text_stats": {
        "description": "Count words, characters, and lines in text.",
        "run": run_text_stats,
    },
    "task_plan": {
        "description": "Turn a task description into a simple checklist.",
        "run": run_task_plan,
    },
}
