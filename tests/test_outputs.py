import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and is a JSON object carrying the three required keys."""
    assert REPORT.exists(), "no report.json at /app/report.json"
    data = _load()
    assert isinstance(data, dict), "report.json is not a JSON object"
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"missing key: {key}"


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines in the log (6)."""
    assert _load()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs in the log (3)."""
    assert _load()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path (/index.html)."""
    assert _load()["top_path"] == "/index.html"
