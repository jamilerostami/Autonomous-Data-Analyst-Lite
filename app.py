
from pathlib import Path
import tempfile
import os

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.data_loader import load_data
from src.data_profiler import profile_data
from src.data_cleaner import clean_data
from src.analyzer import analyze_data
from src.visualizer import (
    plot_histogram,
    plot_bar_chart,
    plot_correlation_heatmap,
)
from src.report_generator import generate_html_report


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Autonomous Data Analyst Lite",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# TRANSLATIONS
# ============================================================

TRANSLATIONS = {
    "English": {
        "app_name": "Autonomous Data Analyst Lite",
        "navigation": "Navigation",
        "dashboard": "Dashboard",
        "upload": "Upload Data",
        "analysis": "Data Analysis",
        "cleaning": "Data Cleaning",
        "reports": "Reports",
        "about": "About",
        "welcome": "Welcome to Autonomous Data Analyst Lite",
        "subtitle": "Your lightweight assistant for exploring and analyzing datasets.",
        "quick_access": "Quick Access",
        "dataset_overview": "Dataset Overview",
        "no_data": "No dataset has been uploaded yet.",
        "upload_first": "Upload a CSV or Excel file to get started.",
        "upload_title": "Upload Your Dataset",
        "upload_instruction": "Choose a CSV or Excel file.",
        "upload_success": "Dataset uploaded successfully.",
        "upload_error": "An error occurred while loading the file:",
        "preview": "Data Preview",
        "rows": "Rows",
        "columns": "Columns",
        "missing": "Missing Cells",
        "duplicates": "Duplicate Rows",
        "memory": "Memory Usage (MB)",
        "analysis_title": "Statistical Analysis",
        "numeric_summary": "Numerical Summary",
        "categorical_summary": "Categorical Summary",
        "correlation": "Correlation Matrix",
        "correlation_method": "Correlation Method",
        "pearson": "Pearson",
        "spearman": "Spearman",
        "kendall": "Kendall",
        "visualizations": "Visualizations",
        "histogram": "Histogram",
        "bar_chart": "Bar Chart",
        "heatmap": "Correlation Heatmap",
        "select_column": "Select a column",
        "no_numeric": "No suitable numerical columns were found.",
        "no_categorical": "No categorical columns were found.",
        "not_enough_numeric": "At least two numerical columns are required.",
        "cleaning_title": "Data Cleaning",
        "remove_duplicates": "Remove duplicate rows",
        "missing_strategy": "Missing Value Strategy",
        "none": "Do not change missing values",
        "drop": "Drop rows with missing values",
        "mean": "Replace missing numerical values with mean",
        "median": "Replace missing numerical values with median",
        "clean_button": "Clean Dataset",
        "clean_success": "Dataset cleaned successfully.",
        "clean_preview": "Cleaned Data Preview",
        "download_cleaned": "Download Cleaned Dataset",
        "reports_title": "Generate Reports",
        "generate_report": "Generate HTML Report",
        "report_success": "Report generated successfully.",
        "download_report": "Download HTML Report",
        "report_not_available": "No report has been generated yet.",
        "about_title": "About This Project",
        "about_text": (
            "Autonomous Data Analyst Lite is a lightweight data analysis "
            "application built with Python and Streamlit. It provides "
            "data profiling, cleaning, statistical analysis, visualization "
            "and HTML report generation."
        ),
        "creator": "Created by Jamile Rostami",
        "language": "Language",
        "go_dashboard": "Go to Dashboard",
        "go_upload": "Upload Data",
        "go_analysis": "Analyze Data",
        "go_cleaning": "Clean Data",
        "go_reports": "Generate Report",
        "no_cleaned_data": "Clean the dataset first.",
        "download_original": "Download Original Dataset",
        "file_info": "File Information",
        "column_profiles": "Column Profiles",
        "select_chart": "Choose Visualization",
        "chart_type": "Chart Type",
        "top_n": "Number of categories",
        "bins": "Number of bins",
        "report_error": "Could not generate the report:",
        "clean_error": "Could not clean the dataset:",
    },

    "فارسی": {
        "app_name": "تحلیلگر خودکار داده - نسخه سبک",
        "navigation": "بخش‌های برنامه",
        "dashboard": "داشبورد",
        "upload": "بارگذاری داده",
        "analysis": "تحلیل داده",
        "cleaning": "پاک‌سازی داده",
        "reports": "گزارش‌ها",
        "about": "درباره پروژه",
        "welcome": "به تحلیلگر خودکار داده خوش آمدید",
        "subtitle": "ابزاری سبک برای بررسی، پاک‌سازی و تحلیل مجموعه‌داده‌ها.",
        "quick_access": "دسترسی سریع",
        "dataset_overview": "نمای کلی مجموعه‌داده",
        "no_data": "هنوز هیچ مجموعه‌داده‌ای بارگذاری نشده است.",
        "upload_first": "برای شروع، یک فایل CSV یا Excel بارگذاری کنید.",
        "upload_title": "بارگذاری مجموعه‌داده",
        "upload_instruction": "فایل CSV یا Excel موردنظر خود را انتخاب کنید.",
        "upload_success": "مجموعه‌داده با موفقیت بارگذاری شد.",
        "upload_error": "هنگام بارگذاری فایل خطایی رخ داد:",
        "preview": "پیش‌نمایش داده‌ها",
        "rows": "تعداد ردیف‌ها",
        "columns": "تعداد ستون‌ها",
        "missing": "سلول‌های خالی",
        "duplicates": "ردیف‌های تکراری",
        "memory": "حجم حافظه (مگابایت)",
        "analysis_title": "تحلیل آماری داده‌ها",
        "numeric_summary": "خلاصه آماری ستون‌های عددی",
        "categorical_summary": "خلاصه آماری ستون‌های دسته‌ای",
        "correlation": "ماتریس همبستگی",
        "correlation_method": "روش محاسبه همبستگی",
        "pearson": "پیرسون",
        "spearman": "اسپیرمن",
        "kendall": "کندال",
        "visualizations": "نمودارها و مصورسازی",
        "histogram": "نمودار هیستوگرام",
        "bar_chart": "نمودار میله‌ای",
        "heatmap": "نقشه حرارتی همبستگی",
        "select_column": "یک ستون انتخاب کنید",
        "no_numeric": "ستون عددی مناسبی پیدا نشد.",
        "no_categorical": "ستون دسته‌ای پیدا نشد.",
        "not_enough_numeric": "حداقل دو ستون عددی موردنیاز است.",
        "cleaning_title": "پاک‌سازی مجموعه‌داده",
        "remove_duplicates": "حذف ردیف‌های تکراری",
        "missing_strategy": "روش مدیریت مقادیر گمشده",
        "none": "بدون تغییر مقادیر گمشده",
        "drop": "حذف ردیف‌های دارای مقدار گمشده",
        "mean": "جایگزینی مقادیر گمشده عددی با میانگین",
        "median": "جایگزینی مقادیر گمشده عددی با میانه",
        "clean_button": "اجرای پاک‌سازی",
        "clean_success": "پاک‌سازی داده‌ها با موفقیت انجام شد.",
        "clean_preview": "پیش‌نمایش داده‌های پاک‌سازی‌شده",
        "download_cleaned": "دریافت فایل داده‌های پاک‌سازی‌شده",
        "reports_title": "تولید گزارش",
        "generate_report": "تولید گزارش HTML",
        "report_success": "گزارش با موفقیت تولید شد.",
        "download_report": "دریافت گزارش HTML",
        "report_not_available": "هنوز گزارشی تولید نشده است.",
        "about_title": "درباره این پروژه",
        "about_text": (
            "تحلیلگر خودکار داده نسخه سبک، یک برنامه تحلیل داده مبتنی بر "
            "پایتون و Streamlit است. این ابزار قابلیت بارگذاری داده، "
            "پروفایل‌سازی، پاک‌سازی، تحلیل آماری، مصورسازی و تولید گزارش "
            "HTML را فراهم می‌کند."
        ),
        "creator": "توسعه‌دهنده: جمیله رستمی",
        "language": "زبان",
        "go_dashboard": "رفتن به داشبورد",
        "go_upload": "بارگذاری داده",
        "go_analysis": "تحلیل داده",
        "go_cleaning": "پاک‌سازی داده",
        "go_reports": "تولید گزارش",
        "no_cleaned_data": "ابتدا داده‌ها را پاک‌سازی کنید.",
        "download_original": "دریافت فایل اصلی",
        "file_info": "اطلاعات فایل",
        "column_profiles": "مشخصات ستون‌ها",
        "select_chart": "انتخاب نمودار",
        "chart_type": "نوع نمودار",
        "top_n": "تعداد دسته‌ها",
        "bins": "تعداد بازه‌ها",
        "report_error": "تولید گزارش با خطا مواجه شد:",
        "clean_error": "پاک‌سازی داده‌ها با خطا مواجه شد:",
    },
}


# ============================================================
# SESSION STATE
# ============================================================

DEFAULT_STATE = {
    "df": None,
    "cleaned_df": None,
    "uploaded_filename": None,
    "profile": None,
    "analysis_results": None,
    "report_path": None,
    "pending_page": None,
    "navigation_radio": None,
    "uploaded_file_signature": None,
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ============================================================

# CUSTOM CSS
# ============================================================

def apply_custom_css(language):

    is_persian = language == "فارسی"
    direction = "rtl" if is_persian else "ltr"
    text_align = "right" if is_persian else "left"

    if is_persian:
        sidebar_css = """
        /* Reverse the main application layout */
        [data-testid="stAppViewContainer"] {
            direction: rtl !important;
        }

        [data-testid="stAppViewContainer"] > div:first-child {
            direction: rtl !important;
        }

        [data-testid="stSidebar"] {
            order: 2 !important;
            right: 0 !important;
            left: auto !important;
            border-left: 1px solid #DCE4ED !important;
            border-right: none !important;
        }

        [data-testid="stSidebar"] > div:first-child {
            direction: rtl !important;
        }

        [data-testid="stMain"] {
            direction: rtl !important;
        }

        /* Streamlit main horizontal layout */
        [data-testid="stAppViewContainer"] section[data-testid="stSidebar"] {
            margin-left: 0 !important;
            margin-right: 0 !important;
        }
        """
    else:
        sidebar_css = """
        [data-testid="stAppViewContainer"] {
            direction: ltr !important;
        }

        [data-testid="stSidebar"] {
            order: 0 !important;
            left: 0 !important;
            right: auto !important;
            border-right: 1px solid #DCE4ED !important;
            border-left: none !important;
        }

        [data-testid="stSidebar"] > div:first-child {
            direction: ltr !important;
        }

        [data-testid="stMain"] {
            direction: ltr !important;
        }
        """

    st.markdown(
        f"""
        <style>

        @import url(
            'https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&display=swap'
        );

        html, body, [class*="css"] {{
            font-family: 'Vazirmatn', sans-serif;
        }}

        .stApp {{
            background-color: #F4F7FB;
        }}

        {sidebar_css}

        /* Sidebar appearance */

        [data-testid="stSidebar"] {{
            background: linear-gradient(
                180deg,
                #173B67 0%,
                #102C4D 100%
            ) !important;
        }}

        [data-testid="stSidebar"] * {{
            text-align: {text_align};
        }}

        [data-testid="stSidebar"] label {{
            color: #FFFFFF !important;
        }}

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {{
            color: #FFFFFF;
        }}

        /* Language selector */

        [data-testid="stSidebar"] div[data-baseweb="select"] > div {{
            background-color: #FFFFFF !important;
            border: 1px solid #D7E1EC !important;
            border-radius: 8px !important;
            min-height: 42px !important;
        }}

        [data-testid="stSidebar"] div[data-baseweb="select"] input {{
            color: #173B67 !important;
            -webkit-text-fill-color: #173B67 !important;
        }}

        [data-testid="stSidebar"] div[data-baseweb="select"] span {{
            color: #173B67 !important;
        }}

        [data-testid="stSidebar"] div[data-baseweb="select"] svg {{
            fill: #173B67 !important;
        }}

        /* Dropdown menu */

        [data-baseweb="popover"] {{
            background-color: #FFFFFF !important;
        }}

        [data-baseweb="menu"] {{
            background-color: #FFFFFF !important;
        }}

        [data-baseweb="menu"] li {{
            background-color: #FFFFFF !important;
            color: #173B67 !important;
        }}

        [data-baseweb="menu"] li span {{
            color: #173B67 !important;
        }}

        [data-baseweb="menu"] li:hover {{
            background-color: #EAF1F8 !important;
        }}

        /* Main headings */

        .main-title {{
            color: #173B67;
            font-size: 30px;
            font-weight: 800;
            text-align: {text_align};
            margin-bottom: 8px;
        }}

        .subtitle {{
            color: #65758B;
            font-size: 15px;
            text-align: {text_align};
            margin-bottom: 25px;
        }}

        .section-title {{
            color: #173B67;
            font-size: 22px;
            font-weight: 700;
            text-align: {text_align};
            margin-top: 15px;
            margin-bottom: 15px;
        }}

        /* Dashboard metric cards */

        .metric-card {{
            background: white;
            padding: 20px;
            border-radius: 12px;
            border: 1px solid #E5EAF1;
            box-shadow: 0 2px 8px rgba(20, 45, 80, 0.04);
            text-align: center;
            min-height: 105px;
        }}

        .metric-label {{
            color: #65758B;
            font-size: 14px;
        }}

        .metric-value {{
            color: #173B67;
            font-size: 27px;
            font-weight: 800;
        }}

        .footer {{
            color: #8A98A9;
            font-size: 12px;
            text-align: center;
            padding: 20px 0;
        }}

        .block-container {{
            direction: {direction};
            padding-top: 2rem;
        }}

        div[data-testid="stDataFrame"] {{
            direction: {direction};
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def load_uploaded_dataset(uploaded_file):

    suffix = Path(uploaded_file.name).suffix
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix,
        ) as temp_file:

            temp_file.write(uploaded_file.getvalue())
            temp_path = temp_file.name

        return load_data(temp_path)

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


def navigate_to(page_label):
    """
    Queue navigation.
    The navigation radio is updated before its widget is created.
    """
    st.session_state.pending_page = page_label


def metric_card(label, value):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_dataframe(dataframe):

    if dataframe is not None and not dataframe.empty:
        st.dataframe(
            dataframe,
            use_container_width=True,
        )


def get_dataset_metrics(df):
    """
    Calculate dashboard metrics directly from the actual DataFrame.

    This avoids relying on potentially outdated or incomplete
    profile values stored in session state.
    """

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_usage": round(
            df.memory_usage(index=True, deep=True).sum() / (1024 ** 2),
            2,
        ),
    }


def prepare_report():

    if st.session_state.df is None:
        return None

    profile = profile_data(st.session_state.df)
    st.session_state.profile = profile

    analysis_results = st.session_state.analysis_results

    if analysis_results is None:
        analysis_results = analyze_data(st.session_state.df)
        st.session_state.analysis_results = analysis_results

    return profile, analysis_results


# ============================================================
# LANGUAGE SELECTION
# ============================================================

if "language" not in st.session_state:
    st.session_state.language = "فارسی"

with st.sidebar:

    st.markdown(
        """
        <div style="text-align:center; padding:15px 5px;">
            <div style="font-size:38px;">📊</div>
            <div style="font-size:18px; font-weight:800; color:white;">
                Autonomous Data Analyst
            </div>
            <div style="font-size:12px; color:white; opacity:0.8;">
                Lite Edition
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    language = st.selectbox(
        "Language / زبان",
        options=["فارسی", "English"],
        index=0 if st.session_state.language == "فارسی" else 1,
        key="language_selector",
    )

    st.session_state.language = language


t = TRANSLATIONS[language]

apply_custom_css(language)


# ============================================================
# NAVIGATION STATE
# IMPORTANT: Apply pending navigation BEFORE creating radio.
# ============================================================

page_labels = [
    t["dashboard"],
    t["upload"],
    t["analysis"],
    t["cleaning"],
    t["reports"],
    t["about"],
]

if st.session_state.pending_page is not None:

    requested_page = st.session_state.pending_page
    st.session_state.pending_page = None

    if requested_page in page_labels:
        st.session_state.navigation_radio = requested_page
    else:
        st.session_state.navigation_radio = t["dashboard"]


if st.session_state.navigation_radio not in page_labels:
    st.session_state.navigation_radio = t["dashboard"]


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:

    st.markdown("---")

    selected_page = st.radio(
        t["navigation"],
        options=page_labels,
        key="navigation_radio",
        label_visibility="collapsed",
    )

    st.markdown("---")

    st.caption(t["creator"])


# ============================================================
# PAGE: DASHBOARD
# ============================================================

if selected_page == t["dashboard"]:

    st.markdown(
        f'<div class="main-title">{t["welcome"]}</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="subtitle">{t["subtitle"]}</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="section-title">{t["quick_access"]}</div>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        if st.button(
            f"📁 {t['go_upload']}",
            use_container_width=True,
        ):
            navigate_to(t["upload"])
            st.rerun()

    with col2:

        if st.button(
            f"📊 {t['go_analysis']}",
            use_container_width=True,
        ):
            navigate_to(t["analysis"])
            st.rerun()

    with col3:

        if st.button(
            f"🧹 {t['go_cleaning']}",
            use_container_width=True,
        ):
            navigate_to(t["cleaning"])
            st.rerun()

    col4, col5 = st.columns(2)

    with col4:

        if st.button(
            f"📄 {t['go_reports']}",
            use_container_width=True,
        ):
            navigate_to(t["reports"])
            st.rerun()

    with col5:

        if st.button(
            f"🏠 {t['go_dashboard']}",
            use_container_width=True,
        ):
            navigate_to(t["dashboard"])
            st.rerun()

    st.markdown("---")

    st.markdown(
        f'<div class="section-title">{t["dataset_overview"]}</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.df is None:

        st.info(t["no_data"])
        st.write(t["upload_first"])

        if st.button(
            t["go_upload"],
            use_container_width=True,
        ):
            navigate_to(t["upload"])
            st.rerun()

    else:

        # Use the actual uploaded DataFrame.
        # Do not use cached profile values for dashboard metrics.

        df = st.session_state.df

        metrics = get_dataset_metrics(df)

        # Refresh the profile for other application sections.
        st.session_state.profile = profile_data(df)

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            metric_card(
                t["rows"],
                f"{metrics['rows']:,}",
            )

        with c2:
            metric_card(
                t["columns"],
                f"{metrics['columns']:,}",
            )

        with c3:
            metric_card(
                t["missing"],
                f"{metrics['missing_cells']:,}",
            )

        with c4:
            metric_card(
                t["duplicates"],
                f"{metrics['duplicate_rows']:,}",
            )

        st.markdown("---")

        st.markdown(f"**{t['preview']}**")

        show_dataframe(df.head(10))


# ============================================================
# PAGE: UPLOAD
# ============================================================

elif selected_page == t["upload"]:

    st.markdown(
        f'<div class="main-title">{t["upload_title"]}</div>',
        unsafe_allow_html=True,
    )

    st.write(t["upload_instruction"])

    uploaded_file = st.file_uploader(
        t["upload_instruction"],
        type=["csv", "xlsx", "xls"],
        key="dataset_uploader",
    )

    if uploaded_file is not None:

        # File name and size identify a newly uploaded file.
        file_signature = (
            uploaded_file.name,
            uploaded_file.size,
        )

        if st.session_state.uploaded_file_signature != file_signature:

            try:

                with st.spinner("Loading dataset..."):

                    df = load_uploaded_dataset(uploaded_file)

                    if not isinstance(df, pd.DataFrame):
                        raise TypeError(
                            "The loaded data is not a pandas DataFrame."
                        )

                    st.session_state.df = df.copy()
                    st.session_state.cleaned_df = None
                    st.session_state.uploaded_filename = uploaded_file.name
                    st.session_state.uploaded_file_signature = file_signature
                    st.session_state.profile = profile_data(df)
                    st.session_state.analysis_results = None
                    st.session_state.report_path = None

                st.success(t["upload_success"])

            except Exception as error:

                st.error(f"{t['upload_error']} {error}")

    if st.session_state.df is not None:

        df = st.session_state.df

        st.markdown("---")

        st.markdown(f"### {t['file_info']}")

        st.write(
            f"**{t['upload_title']}:** "
            f"{st.session_state.uploaded_filename}"
        )

        st.markdown(f"### {t['preview']}")

        show_dataframe(df.head(20))

        csv_data = df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            t["download_original"],
            data=csv_data,
            file_name="original_dataset.csv",
            mime="text/csv",
        )

        if st.session_state.profile is not None:

            st.markdown(f"### {t['column_profiles']}")

            profiles = st.session_state.profile.get(
                "column_profiles",
                [],
            )

            if profiles:
                show_dataframe(pd.DataFrame(profiles))


# ============================================================
# PAGE: ANALYSIS
# ============================================================

elif selected_page == t["analysis"]:

    st.markdown(
        f'<div class="main-title">{t["analysis_title"]}</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.df is None:

        st.warning(t["no_data"])

        if st.button(t["go_upload"]):
            navigate_to(t["upload"])
            st.rerun()

    else:

        df = st.session_state.df

        method_labels = {
            t["pearson"]: "pearson",
            t["spearman"]: "spearman",
            t["kendall"]: "kendall",
        }

        selected_method = st.selectbox(
            t["correlation_method"],
            options=list(method_labels.keys()),
        )

        correlation_method = method_labels[selected_method]

        try:

            results = analyze_data(
                df,
                correlation_method=correlation_method,
            )

            st.session_state.analysis_results = results

            st.markdown(f"### {t['numeric_summary']}")

            numeric_summary = results.get("numeric_summary")

            if numeric_summary is not None:
                show_dataframe(numeric_summary)
            else:
                st.info(t["no_numeric"])

            st.markdown(f"### {t['categorical_summary']}")

            categorical_summary = results.get("categorical_summary")

            if categorical_summary is not None:
                show_dataframe(categorical_summary)
            else:
                st.info(t["no_categorical"])

            st.markdown("---")

            st.markdown(f"### {t['correlation']}")

            correlation = results.get("correlation")

            if correlation is not None and not correlation.empty:
                show_dataframe(correlation)
            else:
                st.info(t["not_enough_numeric"])

            st.markdown("---")

            st.markdown(f"### {t['visualizations']}")

            numeric_columns = (
                correlation.columns.tolist()
                if correlation is not None and not correlation.empty
                else []
            )

            categorical_columns = df.select_dtypes(
                include=["object", "category", "string"]
            ).columns.tolist()

            chart_type = st.selectbox(
                t["select_chart"],
                options=[
                    t["histogram"],
                    t["bar_chart"],
                    t["heatmap"],
                ],
            )

            if chart_type == t["histogram"]:

                if numeric_columns:

                    column = st.selectbox(
                        t["select_column"],
                        numeric_columns,
                        key="histogram_column",
                    )

                    bins = st.slider(
                        t["bins"],
                        min_value=5,
                        max_value=50,
                        value=10,
                    )

                    figure = plot_histogram(
                        df,
                        column,
                        bins=bins,
                    )

                    st.pyplot(figure)
                    plt.close(figure)

                else:
                    st.info(t["no_numeric"])

            elif chart_type == t["bar_chart"]:

                if categorical_columns:

                    column = st.selectbox(
                        t["select_column"],
                        categorical_columns,
                        key="bar_column",
                    )

                    top_n = st.slider(
                        t["top_n"],
                        min_value=5,
                        max_value=30,
                        value=10,
                    )

                    figure = plot_bar_chart(
                        df,
                        column,
                        top_n=top_n,
                    )

                    st.pyplot(figure)
                    plt.close(figure)

                else:
                    st.info(t["no_categorical"])

            elif chart_type == t["heatmap"]:

                if len(numeric_columns) >= 2:

                    figure = plot_correlation_heatmap(
                        df[numeric_columns]
                    )

                    st.pyplot(figure)
                    plt.close(figure)

                else:
                    st.info(t["not_enough_numeric"])

        except Exception as error:

            st.error(f"{t['analysis_title']}: {error}")


# ============================================================
# PAGE: CLEANING
# ============================================================

elif selected_page == t["cleaning"]:

    st.markdown(
        f'<div class="main-title">{t["cleaning_title"]}</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.df is None:

        st.warning(t["no_data"])

        if st.button(t["go_upload"]):
            navigate_to(t["upload"])
            st.rerun()

    else:

        original_df = st.session_state.df

        remove_duplicates = st.checkbox(
            t["remove_duplicates"],
            value=True,
        )

        strategy_labels = {
            t["none"]: "none",
            t["drop"]: "drop",
            t["mean"]: "mean",
            t["median"]: "median",
        }

        selected_strategy = st.selectbox(
            t["missing_strategy"],
            options=list(strategy_labels.keys()),
        )

        missing_strategy = strategy_labels[selected_strategy]

        if st.button(
            t["clean_button"],
            type="primary",
            use_container_width=True,
        ):

            try:

                cleaned = clean_data(
                    original_df,
                    remove_duplicates=remove_duplicates,
                    missing_strategy=missing_strategy,
                )

                st.session_state.cleaned_df = cleaned

                st.success(t["clean_success"])

            except Exception as error:

                st.error(f"{t['clean_error']} {error}")

        if st.session_state.cleaned_df is not None:

            cleaned_df = st.session_state.cleaned_df

            st.markdown("---")

            st.markdown(f"### {t['clean_preview']}")

            show_dataframe(cleaned_df.head(20))

            csv_data = cleaned_df.to_csv(
                index=False
            ).encode("utf-8-sig")

            st.download_button(
                label=t["download_cleaned"],
                data=csv_data,
                file_name="cleaned_dataset.csv",
                mime="text/csv",
            )


# ============================================================
# PAGE: REPORTS
# ============================================================

elif selected_page == t["reports"]:

    st.markdown(
        f'<div class="main-title">{t["reports_title"]}</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.df is None:

        st.warning(t["no_data"])

        if st.button(t["go_upload"]):
            navigate_to(t["upload"])
            st.rerun()

    else:

        st.write(t["reports_title"])

        if st.button(
            t["generate_report"],
            type="primary",
            use_container_width=True,
        ):

            try:

                report_data = prepare_report()

                if report_data is None:

                    st.warning(t["no_data"])

                else:

                    profile, analysis_results = report_data

                    reports_directory = Path("reports")

                    reports_directory.mkdir(
                        parents=True,
                        exist_ok=True,
                    )

                    report_path = (
                        reports_directory
                        / "analysis_report.html"
                    )

                    generate_html_report(
                        profile,
                        analysis_results,
                        output_path=str(report_path),
                    )

                    st.session_state.report_path = str(
                        report_path.resolve()
                    )

                    st.success(t["report_success"])

            except Exception as error:

                st.error(f"{t['report_error']} {error}")

        report_path = st.session_state.report_path

        if report_path and Path(report_path).exists():

            with open(report_path, "rb") as report_file:

                st.download_button(
                    label=t["download_report"],
                    data=report_file.read(),
                    file_name="analysis_report.html",
                    mime="text/html",
                    use_container_width=True,
                )

        else:

            st.info(t["report_not_available"])


# ============================================================
# PAGE: ABOUT
# ============================================================

elif selected_page == t["about"]:

    st.markdown(
        f'<div class="main-title">{t["about_title"]}</div>',
        unsafe_allow_html=True,
    )

    st.write(t["about_text"])

    st.markdown("---")

    st.markdown("### Autonomous Data Analyst Lite")

    st.write(
        """
        **Main Features**

        - CSV and Excel data loading
        - Automatic data profiling
        - Missing value handling
        - Duplicate row removal
        - Numerical and categorical analysis
        - Correlation analysis
        - Data visualization
        - HTML report generation
        """
    )

    st.markdown("---")

    st.caption(t["creator"])


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    f"""
    <div class="footer">
        {t["app_name"]} | {t["creator"]}
    </div>
    """,
    unsafe_allow_html=True,
)
