# tests/test_process_logs.py

import pytest
import pandas as pd
import tempfile
import os
from src.process_logs import read_and_validate, generate_summary


def test_generate_summary():
    """Test that summary counts and averages are correct."""
    data = {
        "service": ["auth", "auth", "payment", "auth"],
        "level": ["ERROR", "INFO", "ERROR", "ERROR"],
        "duration_ms": [100.0, 200.0, 150.0, 50.0],
    }
    df = pd.DataFrame(data)
    summary = generate_summary(df)
    summary = summary.set_index("service")

    assert summary.loc["auth", "total_events"] == 3
    assert summary.loc["auth", "error_events"] == 2
    assert summary.loc["auth", "avg_duration_ms"] == round((100 + 200 + 50) / 3, 2)

    assert summary.loc["payment", "total_events"] == 1
    assert summary.loc["payment", "error_events"] == 1


def test_read_and_validate_filters_nonpositive():
    """Test that rows with non-positive duration_ms are dropped."""
    data = "service,level,duration_ms\nauth,INFO,100\npayment,ERROR,-5\ndb,INFO,0\nauth,ERROR,200\n"

    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as tmp:
        tmp.write(data)
        tmp_path = tmp.name

    try:
        df = read_and_validate(tmp_path)
        assert len(df) == 2
        assert (df["duration_ms"] > 0).all()
    finally:
        os.unlink(tmp_path)
