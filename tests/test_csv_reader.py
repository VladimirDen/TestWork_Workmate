import tempfile
from services.csv_reader import read_csv_files


def test_read_csv():
    content = """title,ctr,retention_rate
Video A,20,30
"""

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as f:
        f.write(content)
        f.flush()

        data = read_csv_files([f.name])

    assert len(data) == 1
    assert data[0]["title"] == "Video A"
    assert data[0]["ctr"] == 20.0

