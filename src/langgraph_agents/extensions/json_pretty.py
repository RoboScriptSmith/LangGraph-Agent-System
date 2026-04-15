import json
def pretty_json(obj) -> str:
    return json.dumps(obj, indent=2, sort_keys=True)
