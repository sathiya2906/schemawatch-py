"""Zero-dependency JSON Schema subset validator guarding bool-vs-int pitfalls."""
from typing import Any


def _type_matches(value: Any, expected: str) -> bool:
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "integer":
        # Python bool subclasses int; explicitly reject booleans for integer fields.
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "string":
        return isinstance(value, str)
    if expected == "array":
        return isinstance(value, list)
    if expected == "object":
        return isinstance(value, dict)
    if expected == "null":
        return value is None
    return False


def validate(data: Any, schema: dict, path: str = "$") -> list[str]:
    errors: list[str] = []
    if "type" in schema and not _type_matches(data, schema["type"]):
        return [f"{path}: expected {schema['type']}, got {type(data).__name__}"]
    if schema.get("type") == "object" and isinstance(data, dict):
        for req in schema.get("required", []):
            if req not in data:
                errors.append(f"{path}: missing required key '{req}'")
        for k, sub_schema in schema.get("properties", {}).items():
            if k in data:
                errors.extend(validate(data[k], sub_schema, f"{path}.{k}"))
    if schema.get("type") == "array" and isinstance(data, list) and "items" in schema:
        for i, item in enumerate(data):
            errors.extend(validate(item, schema["items"], f"{path}[{i}]"))
    if "enum" in schema and data not in schema["enum"]:
        errors.append(f"{path}: value {data!r} not in allowed enum {schema['enum']}")
    return errors
