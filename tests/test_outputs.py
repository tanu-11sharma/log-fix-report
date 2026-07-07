import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    """The agent produced a report file."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_report_schema():
    """report.json has exactly the three keys instruction.md names, with correct types."""
    data = json.loads(REPORT_PATH.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(data["total_requests"], int)
    assert isinstance(data["unique_ips"], int)
    assert isinstance(data["top_path"], str)


def test_report_values():
    """total_requests, unique_ips, and top_path match the fixed /app/access.log input."""
    data = json.loads(REPORT_PATH.read_text())
    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"
