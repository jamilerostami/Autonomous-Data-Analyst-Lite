
from pathlib import Path
from datetime import datetime
from io import BytesIO
import base64
import html


def _figure_to_base64(figure):
    """Convert a Matplotlib figure to a Base64 PNG image."""

    buffer = BytesIO()

    figure.savefig(
        buffer,
        format="png",
        bbox_inches="tight",
        dpi=120
    )

    buffer.seek(0)

    image_data = base64.b64encode(
        buffer.read()
    ).decode("utf-8")

    buffer.close()

    return image_data


def _contains_persian(text):
    """Check whether text contains Persian or Arabic characters."""

    return any(
        "\u0600" <= char <= "\u06FF"
        or "\u0750" <= char <= "\u077F"
        or "\u08A0" <= char <= "\u08FF"
        for char in str(text)
    )


def generate_html_report(
    profile,
    analysis_results,
    output_path="reports/analysis_report.html",
    figures=None
):
    """
    Generate a bilingual HTML report supporting
    Persian RTL and English LTR content.
    """

    output_file = Path(output_path)

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Detect report language from column names
    column_names = profile.get("column_names", [])

    is_persian = any(
        _contains_persian(column)
        for column in column_names
    )

    language = "fa" if is_persian else "en"
    direction = "rtl" if is_persian else "ltr"

    # Generate statistical tables
    numeric_html = analysis_results[
        "numeric_summary"
    ].to_html(
        classes="data-table",
        border=0
    )

    categorical_html = analysis_results[
        "categorical_summary"
    ].to_html(
        index=False,
        classes="data-table",
        border=0
    )

    correlation_html = analysis_results[
        "correlation"
    ].to_html(
        classes="data-table",
        border=0
    )

    # Embed charts
    charts_html = ""

    if figures:
        for chart_title, figure in figures.items():

            image_data = _figure_to_base64(figure)

            safe_title = html.escape(str(chart_title))

            charts_html += f"""
            <div class="chart">
                <h3>{safe_title}</h3>
                <img
                    src="data:image/png;base64,{image_data}"
                    alt="{safe_title}"
                >
            </div>
            """

    # Report labels
    if is_persian:
        title = "گزارش تحلیل داده‌ها"
        overview = "نمای کلی داده‌ها"
        numeric_title = "خلاصه آماری متغیرهای عددی"
        categorical_title = "خلاصه آماری متغیرهای دسته‌ای"
        correlation_title = "ماتریس همبستگی"
        visualization_title = "مصورسازی داده‌ها"
        generated_label = "زمان تولید گزارش"
        rows_label = "تعداد سطرها"
        columns_label = "تعداد ستون‌ها"
        missing_label = "تعداد مقادیر گمشده"
        duplicates_label = "تعداد سطرهای تکراری"
        memory_label = "حافظه مصرف‌شده"
        no_charts = "نموداری برای نمایش وجود ندارد."
    else:
        title = "Data Analysis Report"
        overview = "Dataset Overview"
        numeric_title = "Numeric Summary"
        categorical_title = "Categorical Summary"
        correlation_title = "Correlation Matrix"
        visualization_title = "Data Visualizations"
        generated_label = "Generated"
        rows_label = "Rows"
        columns_label = "Columns"
        missing_label = "Missing Cells"
        duplicates_label = "Duplicate Rows"
        memory_label = "Memory Usage"
        no_charts = "No charts available."

    html_content = f"""
    <!DOCTYPE html>
    <html lang="{language}" dir="{direction}">

    <head>
        <meta charset="UTF-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>{title}</title>

        <style>

            body {{
                font-family: Tahoma, Arial, sans-serif;
                direction: {direction};
                text-align: { "right" if is_persian else "left" };
                margin: 40px;
                background-color: #f5f7fa;
                color: #333;
                line-height: 1.8;
            }}

            h1, h2 {{
                color: #243b53;
            }}

            .section {{
                background: white;
                padding: 20px;
                margin-bottom: 25px;
                border-radius: 10px;
                overflow-x: auto;
            }}

            .data-table {{
                border-collapse: collapse;
                width: 100%;
                direction: {direction};
            }}

            .data-table th,
            .data-table td {{
                padding: 10px;
                border: 1px solid #ddd;
                text-align: center;
            }}

            .data-table th {{
                background-color: #e8eef5;
            }}

            .chart {{
                margin: 25px 0;
                text-align: center;
            }}

            .chart img {{
                max-width: 100%;
                height: auto;
            }}

        </style>

    </head>

    <body>

        <h1>{title}</h1>

        <p>
            {generated_label}:
            {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        </p>

        <div class="section">

            <h2>{overview}</h2>

            <p>{rows_label}: {profile["shape"]["rows"]}</p>

            <p>{columns_label}: {profile["shape"]["columns"]}</p>

            <p>{missing_label}: {profile["missing_cells"]}</p>

            <p>{duplicates_label}: {profile["duplicate_rows"]}</p>

            <p>
                {memory_label}:
                {profile["memory_usage_mb"]:.4f} MB
            </p>

        </div>

        <div class="section">

            <h2>{numeric_title}</h2>

            {numeric_html}

        </div>

        <div class="section">

            <h2>{categorical_title}</h2>

            {categorical_html}

        </div>

        <div class="section">

            <h2>{correlation_title}</h2>

            {correlation_html}

        </div>

        <div class="section">

            <h2>{visualization_title}</h2>

            {charts_html if charts_html else f"<p>{no_charts}</p>"}

        </div>

    </body>

    </html>
    """

    output_file.write_text(
        html_content,
        encoding="utf-8"
    )

    return output_file
