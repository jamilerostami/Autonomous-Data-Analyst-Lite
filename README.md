# Autonomous Data Analyst Lite

A lightweight, interactive data analysis application built with Python, Pandas, and Streamlit.

## Overview

Autonomous Data Analyst Lite helps users explore, clean, analyze, and visualize structured datasets through a simple web interface.

## Features

- CSV and Excel file upload
- Automatic dataset profiling
- Missing value and duplicate detection
- Data cleaning and preprocessing
- Numerical and categorical analysis
- Correlation analysis (Pearson, Spearman, Kendall)
- Interactive data visualizations
- HTML report generation
- Persian and English interface
- Lightweight, CPU-friendly architecture

## Tech Stack

- Python
- Streamlit
- Pandas & NumPy
- Matplotlib & Seaborn
- OpenPyXL
- Pytest

## Project Structure

```text
Autonomous-Data-Analyst-Lite/
├── app.py
├── src/
├── tests/
├── sample_data/
├── reports/
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/jamilerostami/Autonomous-Data-Analyst-Lite.git
cd Autonomous-Data-Analyst-Lite
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Sample Datasets

Sample CSV and Excel files are available in the `sample_data/` directory.

## Testing

Run the test suite:

```bash
pytest tests/ -q
```

## Project Status

Version 1.0 – Initial public release.

This project is under active development. More features and improvements are planned.

## Author

**Jamile Rostami**

GitHub: [@jamilerostami](https://github.com/jamilerostami)

---

# تحلیلگر هوشمند داده – نسخه سبک

یک ابزار تعاملی برای بارگذاری، پاک‌سازی، تحلیل آماری و مصورسازی داده‌ها با استفاده از Python و Streamlit.

### قابلیت‌ها

- بارگذاری فایل‌های CSV و Excel
- پروفایل‌سازی خودکار داده‌ها
- شناسایی مقادیر گمشده و داده‌های تکراری
- پاک‌سازی و آماده‌سازی داده‌ها
- تحلیل متغیرهای عددی و دسته‌ای
- تحلیل همبستگی
- تولید نمودارهای آماری
- ساخت گزارش HTML
- رابط کاربری فارسی و انگلیسی

### اجرا

```bash
pip install -r requirements.txt
streamlit run app.py
```

این پروژه با هدف فراهم‌کردن بستری سبک و کاربردی برای تحلیل داده‌ها توسعه یافته است.
   ## System Architecture

The following diagram illustrates the overall workflow and architecture of Autonomous Data Analyst Lite.

```mermaid
flowchart TD
    A["CSV / Excel Upload"] --> B["Data Loader"]
    B --> C["Data Profiler"]
    C --> D["Data Cleaner"]
    D --> E["Data Analyzer"]
    E --> F["Data Visualizer"]
    E --> G["Report Generator"]
    F --> H["Streamlit Dashboard"]
    G --> H
```
## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png.jpg)

### Data Profiling – Overview
![Data Profiling 1](screenshots/data-profiling1.jpg)

### Data Profiling – Details
![Data Profiling 2](screenshots/data-profiling2.jpg)

## تصاویر محیط برنامه

### داشبورد اصلی
![داشبورد](screenshots/dashboard.png.jpg)

### پروفایل‌سازی داده‌ها – نمای اول
![پروفایل داده‌ها ۱](screenshots/data-profiling1.jpg)

### پروفایل‌سازی داده‌ها – نمای دوم
![پروفایل داده‌ها ۲](screenshots/data-profiling2.jpg)
