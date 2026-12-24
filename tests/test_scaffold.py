"""Scaffold checks only. Analysis tests belong in later parts."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_DIRECTORIES = (
    "data/raw",
    "data/processed",
    "notebooks",
    "src/sales_analysis",
    "reports/figures",
    "docs/guide",
    "tests",
)


def test_project_directories_exist():
    missing = [path for path in EXPECTED_DIRECTORIES if not (ROOT / path).is_dir()]
    assert missing == []


def test_placeholder_package_exists():
    init_file = ROOT / "src" / "sales_analysis" / "__init__.py"
    assert init_file.is_file()
