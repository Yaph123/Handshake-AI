import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_exists_and_valid_json():
    report = _load_report()
    assert isinstance(report, dict)


def test_total_requests():
    report = _load_report()
    assert "total_requests" in report
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    report = _load_report()
    assert "unique_ips" in report
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path():
    report = _load_report()
    assert "top_path" in report
    assert report["top_path"] == EXPECTED_TOP_PATH