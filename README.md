# 🏢 ETL Pipeline: Largest US Companies by Revenue

## 📖 Project Story

This project demonstrates a complete **ETL (Extract, Transform, Load)** pipeline that scrapes data about the largest US companies by revenue from Wikipedia, transforms it for analysis, and presents it through an interactive dashboard.

### The Journey

1. **Extract**: We scrape real-time data from Wikipedia's "List of largest companies in the United States by revenue" page using Python's `requests` and `pandas` libraries.

2. **Transform**: The raw data undergoes cleaning and transformation in a Jupyter notebook, including:
   - Data type conversions (Revenue growth from string percentage to float)
   - Data validation and quality checks
   - Missing value analysis

3. **Load**: The cleaned data powers an interactive Plotly Dash dashboard featuring:
   - Key Performance Indicators (KPIs)
   - Revenue analysis by company and industry
   - Growth metrics visualization
   - Employee distribution insights
   - Geographic headquarters analysis

---

## 🗂️ Project Structure

```
ETL for Portfolio/
├── data/                              # CSV data files
│   ├── largest_us_companies.csv       # Raw extracted data
│   └── largest_us_companies_cleaned.csv  # Transformed data
├── scripts/
│   └── extract.py                     # Data extraction script
├── transform.ipynb                    # Data transformation notebook
├── load_dashboard.py                  # Interactive dashboard
└── README.md                          # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

```bash
pip install pandas requests plotly dash dash-bootstrap-components lxml
```

### Running the Pipeline

1. **Extract Data**:
   ```bash
   cd scripts
   python extract.py
   ```
   Move the generated CSV to the `data/` folder.

2. **Transform Data**:
   Open `transform.ipynb` in Jupyter and run all cells.

3. **Launch Dashboard**:
   ```bash
   python load_dashboard.py
   ```
   Open http://127.0.0.1:8050 in your browser.

---

## 📊 Dashboard Features

- **Interactive Filters**: Filter by industry, top N companies, and revenue growth range
- **KPI Cards**: Total companies, total revenue, average growth, total employees
- **Visualizations**:
  - Top companies by revenue (horizontal bar chart)
  - Revenue distribution by industry (donut chart)
  - Revenue vs Growth scatter plot (bubble chart)
  - Revenue growth comparison
  - Employees by industry
  - Companies by headquarters location
- **Data Table**: Sortable and filterable company data

---

## 🔗 Live Dashboard

**[View Interactive Dashboard](#)** *(Add your deployed link here)*

---

## 🛠️ Technologies Used

- **Python 3.x**
- **pandas** - Data manipulation
- **requests** - Web scraping
- **Plotly** - Interactive visualizations
- **Dash** - Web dashboard framework
- **Dash Bootstrap Components** - UI styling

---

## 📈 Key Insights

- The dataset contains the **top 100 largest US companies** by revenue
- Industries represented include Retail, Technology, Healthcare, and more
- Revenue growth varies significantly across companies and industries
- Major headquarters locations include California, Texas, and Washington

---

## 👤 Author

*Your Name*

---

## 📝 License

This project is open source and available under the MIT License.
