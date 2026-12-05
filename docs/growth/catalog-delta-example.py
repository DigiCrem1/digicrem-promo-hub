"""Offline catalog-change response validator. Example contract only; adapt to the actual endpoint schema."""
import json

def validate(expected, observed):
    if not isinstance(observed, list):
        raise ValueError("Expected a list")
    def index(rows):
        result = {}
        for row in rows:
            if not isinstance(row, dict) or set(row) != {"id", "old", "new"}:
                raise ValueError("Invalid example shape")
            key = row["id"]
            if not isinstance(key, str) or not key or key in result:
                raise ValueError("Invalid or duplicate identifier")
            if not all(isinstance(row[k], str) for k in ("old", "new")):
                raise ValueError("Use exact decimal strings in this example")
            result[key] = (row["old"], row["new"])
        return result
    return index(expected) == index(observed)

if __name__ == "__main__":
    expected = [{"id": "SKU-1", "old": "100.00", "new": "110.00"}]
    assert validate(expected, list(expected))
    assert not validate(expected, [])
    assert not validate(expected, [{"id": "SKU-1", "old": "100.00", "new": "111.00"}])
    try:
        validate(expected, expected + expected)
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate should be rejected")
    print(json.dumps({"synthetic_checks": 4, "status": "PASS"}))
