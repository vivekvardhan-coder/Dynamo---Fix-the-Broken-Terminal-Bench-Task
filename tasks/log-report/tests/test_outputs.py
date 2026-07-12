import json
from pathlib import Path

def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"

def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"

def test_report_structure():
    """The report contains the mandatory keys."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)
    assert "total_requests" in data, "Missing total_requests"
    assert "unique_ips" in data, "Missing unique_ips"
    assert "top_path" in data, "Missing top_path"
    
    # IT MUST HAVE THESE LINES TO CATCH THE ERROR:
    assert data["total_requests"] == 234, f"Incorrect total_requests: expected 234, got {data['total_requests']}"
    assert data["unique_ips"] == 17, f"Incorrect unique_ips: expected 17, got {data['unique_ips']}"
    assert data["top_path"] == "/index.html", f"Incorrect top_path: expected '/index.html', got '{data['top_path']}'"    