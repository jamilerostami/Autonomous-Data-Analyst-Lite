
import pandas as pd
import matplotlib.pyplot as plt

from src.report_generator import generate_html_report


def create_test_data():
    profile = {
        "shape": {"rows": 3, "columns": 2},
        "missing_cells": 0,
        "duplicate_rows": 0,
        "memory_usage_mb": 0.001
    }

    analysis_results = {
        "numeric_summary": pd.DataFrame({
            "mean": [20.0]
        }, index=["price"]),

        "categorical_summary": pd.DataFrame({
            "column": ["category"],
            "count": [3],
            "unique_count": [2],
            "most_frequent": ["A"],
            "frequency": [2]
        }),

        "correlation": pd.DataFrame({
            "price": [1.0]
        }, index=["price"])
    }

    return profile, analysis_results


def test_report_file_creation(tmp_path):
    profile, analysis = create_test_data()

    output_path = tmp_path / "report.html"

    result = generate_html_report(
        profile,
        analysis,
        output_path
    )

    assert result.exists()
    assert result == output_path


def test_report_contains_sections(tmp_path):
    profile, analysis = create_test_data()

    output_path = tmp_path / "report.html"

    generate_html_report(
        profile,
        analysis,
        output_path
    )

    content = output_path.read_text(encoding="utf-8")

    assert "Dataset Overview" in content
    assert "Numeric Summary" in content
    assert "Categorical Summary" in content
    assert "Correlation Matrix" in content


def test_report_contains_embedded_chart(tmp_path):
    profile, analysis = create_test_data()

    figure, ax = plt.subplots()
    ax.plot([1, 2, 3], [10, 20, 30])

    output_path = tmp_path / "report.html"

    try:
        generate_html_report(
            profile,
            analysis,
            output_path,
            figures={"Test Chart": figure}
        )

        content = output_path.read_text(encoding="utf-8")

        assert "Test Chart" in content
        assert "data:image/png;base64," in content

    finally:
        plt.close(figure)


def test_report_without_charts(tmp_path):
    profile, analysis = create_test_data()

    output_path = tmp_path / "report.html"

    generate_html_report(
        profile,
        analysis,
        output_path
    )

    content = output_path.read_text(encoding="utf-8")

    assert "No charts available." in content
