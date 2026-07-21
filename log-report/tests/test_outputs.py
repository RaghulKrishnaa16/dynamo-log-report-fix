import json

def load_report():
    with open("/app/report.json") as f:
        return json.load(f)


def test_total_requests():
    """Verifies instruction criterion: total_requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verifies instruction criterion: unique_ips."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verifies instruction criterion: top_path."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_only_expected_fields():
    """Verifies instruction criterion: only expected fields are present."""
    report = load_report()
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }
