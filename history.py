
import json


def load_history(path, default_system_prompt=None):

    if default_system_prompt is None:
        default_system_prompt = {
            "role": "system",
            "content": "You are a helpful assistant.",
        }
    default_history = [default_system_prompt]

    if not path.exists():
        return default_history

    if path.stat().st_size == 0:
        return default_history

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, list):
            raise ValueError("Saved history is not a list of messages.")

        return data

    except (json.JSONDecodeError, ValueError):
        print(f"Warning: '{path}' is corrupted or invalid. Starting a fresh conversation.")
        return default_history


def save_history(path, messages):
    """Save the full conversation to `path`, creating parent folders if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2)
