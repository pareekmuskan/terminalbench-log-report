# import json
# from pathlib import Path

# REPORT = Path("/app/report.json")


# def test_report_exists():
#     """Success criterion 1: The output file must exist."""
#     assert REPORT.exists(), "report.json was not created"


# def test_report_contents():
#     """Success criteria 2-5: The report contains the correct JSON values."""
#     data = json.loads(REPORT.read_text())

#     assert data["total_requests"] == 6
#     assert data["unique_ips"] == 3
#     assert data["top_path"] == "/index.html"


import json
from pathlib import Path


def load_report():
    with open("/app/report.json") as f:
        return json.load(f)


def test_report_exists():
    """Success Criterion 1: A JSON report is written to /app/report.json."""
    assert Path("/app/report.json").exists(), "report.json was not created"


def test_report_schema():
    """Success Criterion 2: The report contains the required keys."""
    report = load_report()
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_total_requests():
    """Success Criterion 3: total_requests equals 6."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success Criterion 4: unique_ips equals 3."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success Criterion 5: top_path equals '/index.html'."""
    report = load_report()
    assert report["top_path"] == "/index.html"