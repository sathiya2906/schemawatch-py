# schemawatch-py

A zero-dependency **Python** JSON Schema subset validator designed for QA / API contract regression testing, emitting exact JSON-path (`$.field[0]`) errors and explicitly defending against Python's `bool`-as-`int` subclass pitfall.

## Problem & Motivation
In Python, `isinstance(True, int)` evaluates to `True`, allowing booleans to silently pass integer contract checks. `schemawatch-py` strictly distinguishes `boolean` from `integer`/`number` while validating nested objects, arrays, required keys, and allowed enums.

## Validation Flowchart
```mermaid
flowchart TD
  A["Input JSON Data + Schema"] --> B["Check Expected Type (_type_matches)"]
  B --> C{"integer / number?"}
  C -->|Yes| D["Reject bool Explicitly (not isinstance(v, bool))"]
  C -->|No| E["Exact Python Type Check"]
  D & E -->|Mismatch| F["Append '$.path: expected T, got U'"]
  D & E -->|Match| G["Check required Keys & Recurse properties / items"]
  G --> H["Check enum Membership"]
  H --> I["Return Complete List of Errors"]
```

## Run & Test
```bash
python -m pytest -v
```

## License
MIT License — Copyright (c) 2026 Sathiyapriya S.
