from ..reports.performance import PerformanceReport


def test_basic_average_and_sorting():
    rows = [
        {"position": "Dev", "performance": "2"},
        {"position": "Dev", "performance": "4"},
        {"position": "QA", "performance": "1"},
    ]

    report = PerformanceReport()
    result = report.generate(rows)

    assert result[0]["position"] == "Dev"
    assert result[0]["performance"] == 3.0
    assert result[1]["performance"] == 1.0


def test_ignore_invalid_performance():
    rows = [
        {"position": "Dev", "performance": "abc"},
        {"position": "Dev", "performance": "5"},
    ]

    report = PerformanceReport()
    result = report.generate(rows)

    assert result[0]["performance"] == 5.0


def test_ignore_missing_fields():
    rows = [
        {"position": None, "performance": "1"},
        {"position": "Dev", "performance": None},
        {"position": "Dev", "performance": "3"},
    ]

    report = PerformanceReport()
    result = report.generate(rows)

    assert len(result) == 1
    assert result[0]["performance"] == 3.0


def test_format_two_decimals():
    rows = [
        {"position": "Dev", "performance": "4.5"},
    ]

    report = PerformanceReport()
    result = report.generate(rows)

    assert result[0]["performance"] == 4.5
