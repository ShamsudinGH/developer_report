import tempfile
from ..reader import read_csv_files


def write_temp_csv(text):
    f = tempfile.NamedTemporaryFile("w+", delete=False)
    f.write(text)
    f.flush()
    return f.name


def test_reader_reads_one_file():
    fname = write_temp_csv("position,performance\nDev,1\n")

    rows = read_csv_files([fname])

    assert len(rows) == 1
    assert rows[0]["position"] == "Dev"


def test_reader_reads_multiple_files():
    f1 = write_temp_csv("position,performance\nDev,1\n")
    f2 = write_temp_csv("position,performance\nQA,2\n")

    rows = read_csv_files([f1, f2])

    assert len(rows) == 2
    assert rows[1]["position"] == "QA"

