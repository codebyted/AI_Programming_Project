"""Run the notebook's menu with scripted input (outside Colab it asks for a file path)."""
import json
from pathlib import Path

import matplotlib
import pandas as pd
import pytest

matplotlib.use("Agg")  # plt.show() does nothing

NOTEBOOK = Path(__file__).resolve().parents[1] / "AI_data_analyzer.ipynb"
CODE = "\n".join(
    "".join(cell["source"])
    for cell in json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]
    if cell["cell_type"] == "code"
)


@pytest.fixture
def menu(monkeypatch, capsys):
    def run(*lines):
        feed = iter(lines)
        monkeypatch.setattr("builtins.input", lambda prompt="": next(feed))
        exec(compile(CODE, str(NOTEBOOK), "exec"), {"__name__": "__main__"})
        return capsys.readouterr().out

    return run


@pytest.fixture
def sales_csv(tmp_path):
    path = tmp_path / "SALES.CSV"  # upper-case extension
    pd.DataFrame({"region": ["a", "b", "c"], "units": [3.0, 4.0, 5.5]}).to_csv(path, index=False)
    return str(path)


def test_full_menu_walkthrough(menu, sales_csv):
    out = menu("1", sales_csv, "2", "3", "4", "5", "1", "6")

    assert "Dataset loaded" in out
    assert "Columns: ['region', 'units']" in out
    assert "SUMMARY STATISTICS" in out
    assert "Goodbye!" in out


def test_statistics_of_text_only_data_do_not_crash(menu, tmp_path):
    path = tmp_path / "names.csv"
    pd.DataFrame({"name": ["Ann", "Bob", "Ann"]}).to_csv(path, index=False)

    out = menu("1", str(path), "4", "6")

    assert "SUMMARY STATISTICS" in out and "Ann" in out
    assert "Goodbye!" in out


def test_bad_column_number(menu, sales_csv):
    out = menu("1", sales_csv, "5", "x", "6")

    assert "Input must be a number" in out


def test_missing_file_is_reported(menu, tmp_path):
    out = menu("1", str(tmp_path / "nope.csv"), "6")

    assert "Failed to load dataset" in out
