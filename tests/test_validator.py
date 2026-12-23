from src.validator import validate


def test_valid_and_bool_int_guard():
    schema = {
        "type": "object",
        "required": ["id", "name", "status"],
        "properties": {
            "id": {"type": "integer"},
            "name": {"type": "string"},
            "status": {"type": "string", "enum": ["open", "closed"]},
            "tags": {"type": "array", "items": {"type": "string"}},
        },
    }
    assert validate({"id": 7, "name": "api", "status": "open", "tags": ["v1"]}, schema) == []
    errs = validate({"id": True, "name": "api", "status": "pending", "tags": [123]}, schema)
    assert len(errs) == 3
    assert any("expected integer, got bool" in e for e in errs)
