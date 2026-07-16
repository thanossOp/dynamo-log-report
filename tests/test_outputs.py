import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def load_report():
    """Load and parse the JSON report."""
    assert REPORT_PATH.exists(), "report.json does not exist"
    text = REPORT_PATH.read_text().strip()
    assert text, "report.json is empty"
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise AssertionError(f"report.json is not valid JSON: {e}") from e
    return data


def test_report_schema_and_types():
    """Report has required fields with correct types."""
    data = load_report()

    # Required keys
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"Missing field {key!r} in report.json"

    assert isinstance(data["total_requests"], int) and data["total_requests"] > 0
    assert isinstance(data["unique_ips"], int) and data["unique_ips"] > 0
    assert isinstance(data["top_path"], str) and data["top_path"], "top_path must be a non-empty string"


def test_top_path_is_in_log():
    """top_path must actually appear as a requested path in the log."""
    data = load_report()
    top_path = data["top_path"]

    assert LOG_PATH.exists(), "access.log not found at /app/access.log"
    log_text = LOG_PATH.read_text()
    assert top_path in log_text, f"top_path {top_path!r} does not appear in access.log"