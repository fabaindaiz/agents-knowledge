import json
import os


def find_files(root):
    """Names of the *.json files directly under root, sorted."""
    return sorted(
        n for n in os.listdir(root)
        if n.endswith(".json") and os.path.isfile(os.path.join(root, n))
    )


def load(path):
    """Parse one config file. Raises ValueError if it is not a JSON object."""
    with open(path, encoding="utf-8") as fh:
        try:
            data = json.load(fh)
        except json.JSONDecodeError as exc:
            raise ValueError(f"not valid JSON ({exc.msg})") from exc
    if not isinstance(data, dict):
        raise ValueError("top level is not a JSON object")
    return data
