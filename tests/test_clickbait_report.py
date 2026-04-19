from reports.clickbait import ClickbaitReport


def test_clickbait_filter_and_sort():
    data = [
        {"title": "A", "ctr": 20, "retention_rate": 30},
        {"title": "B", "ctr": 10, "retention_rate": 30},
        {"title": "C", "ctr": 18, "retention_rate": 35},
        {"title": "D", "ctr": 25, "retention_rate": 50},
    ]

    report = ClickbaitReport()
    result = report.generate(data)

    assert len(result) == 2
    assert result[0]["title"] == "A"
    assert result[1]["title"] == "C"
