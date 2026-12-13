
import json
from collections import defaultdict

def run(data):
    rows = data["observations"]
    if not isinstance(rows, list) or len(rows) > 10000:
        raise ValueError("observations")
    by_key = defaultdict(dict)
    for row in rows:
        key, label = row["key"], row["observation"]
        if not isinstance(key, str) or not key or not isinstance(label, str) or not label:
            raise ValueError("identity")
        tools = row["tools"]
        if not isinstance(tools, list) or len(tools) > 2048:
            raise ValueError("tools")
        ordered = {}
        for tool in tools:
            name = tool["name"]
            if not isinstance(name, str) or not name or name in ordered:
                raise ValueError("tool name")
            ordered[name] = tool
        rendering = json.dumps(ordered, sort_keys=True, separators=(",", ":"), allow_nan=False)
        if label in by_key[key]:
            raise ValueError("duplicate observation")
        by_key[key][label] = rendering
    differences = [
        {"key": key, "observations": sorted(group)}
        for key, group in sorted(by_key.items()) if len(set(group.values())) > 1
    ]
    return {"keys_checked": len(by_key), "divergent_keys": differences}
