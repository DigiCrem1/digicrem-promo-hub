"""Offline HTTP response checks; no credentials or network calls."""
import json

def classify(status, content_type, body):
    if status == 429:
        return "QUOTA_REVIEW"
    if status in (401, 403):
        return "AUTH_REVIEW"
    if status != 200:
        return "HTTP_REVIEW"
    if content_type.split(";")[0].strip().lower() != "application/json":
        return "CONTENT_TYPE_REVIEW"
    try:
        parsed = json.loads(body)
    except (ValueError, TypeError):
        return "INVALID_JSON"
    if not isinstance(parsed, dict):
        return "SCHEMA_REVIEW"
    return "PARSED_NEEDS_BUSINESS_VALIDATION"

if __name__ == "__main__":
    checks = [(429, "application/json", "{}", "QUOTA_REVIEW"),
              (403, "application/json", "{}", "AUTH_REVIEW"),
              (500, "application/json", "{}", "HTTP_REVIEW"),
              (200, "text/html", "<html>", "CONTENT_TYPE_REVIEW"),
              (200, "application/json", "{", "INVALID_JSON"),
              (200, "application/json", "[]", "SCHEMA_REVIEW"),
              (200, "application/json; charset=utf-8", "{}", "PARSED_NEEDS_BUSINESS_VALIDATION")]
    for status, mime, body, result in checks:
        assert classify(status, mime, body) == result
    print(json.dumps({"synthetic_checks": len(checks), "status": "PASS"}))
