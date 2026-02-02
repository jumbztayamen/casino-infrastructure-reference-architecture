from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import yaml
from jsonschema import validate, ValidationError


def validate_policies(policies_dir: Path) -> bool:
    schema_dir = policies_dir / "schemas"
    if not schema_dir.exists():
        print(f"Schema directory not found: {schema_dir}")
        return False

    # load schemas
    schemas: dict[str, Any] = {}
    for s in schema_dir.glob("*.json"):
        schemas[s.stem] = json.loads(s.read_text())

    ok = True
    for y in policies_dir.glob("*.yaml"):
        try:
            data = yaml.safe_load(y.read_text())
        except Exception as e:
            print(f"Failed to parse YAML {y}: {e}")
            ok = False
            continue

        # choose schema based on filename prefix
        key = y.stem
        schema_key = None
        if key.startswith("sla-tiers"):
            schema_key = "sla-tiers.schema"
        elif key.startswith("rto-rpo"):
            schema_key = "rto-rpo.schema"
        elif key.startswith("change-risk"):
            schema_key = "change-risk.schema"
        elif key.startswith("monitoring"):
            schema_key = "monitoring.schema"

        # attempt matching by known map, fallback to find compatible schema
        if schema_key and schema_key in schemas:
            schema = schemas[schema_key]
            try:
                validate(instance=data, schema=schema)
                print(f"Validated {y.name} against {schema_key}")
            except ValidationError as e:
                print(f"Schema validation failed for {y.name}: {e.message}")
                ok = False
        else:
            # try all schemas until one matches
            matched = False
            for name, schema in schemas.items():
                try:
                    validate(instance=data, schema=schema)
                    print(f"Validated {y.name} against {name}")
                    matched = True
                    break
                except ValidationError:
                    continue
            if not matched:
                print(f"No matching schema validated {y.name}")
                ok = False

    return ok
