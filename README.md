# Interactive US Company Revenue Dashboard Analysis

> A full **ETL (Extract, Transform, Load)** pipeline that scrapes the largest US companies by revenue from Wikipedia, cleans and transforms the data, and presents it through a rich, interactive Plotly Dash dashboard.

---

## Highlights

| Feature | Description |
|---------|-------------|
| **Live Data Extraction** | Scrapes real-time data from [Wikipedia](https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue) |
| **Data Transformation** | Jupyter-based cleaning, type conversion, and validation |
| **Interactive Dashboard** | Dark-themed Plotly Dash app with filters, KPIs, and 6+ chart types |
| **Top 100 Companies** | Covers the largest US companies ranked by annual revenue |

---

## Dashboard Preview

The dashboard runs locally at [`http://127.0.0.1:8050`](http://127.0.0.1:8050) and features:

- **KPI Cards** -- Total companies, total revenue, average growth, total employees
- **Revenue Bar Chart** -- Top N companies by revenue (scrollable)
- **Industry Treemap** -- Revenue distribution across industries
- **Bubble Chart** -- Revenue vs. growth analysis (sized by employee count)
- **Grouped Bar Chart** -- Top industries by revenue and company count
- **Donut Chart** -- Industry revenue share breakdown
- **Lollipop Chart** -- Top companies by employee count
- **Data Table** -- Sortable, filterable company data

---

## Project Structure

```
Interactive US Company Revenue Dashboard Analysis/
|
|-- data/
|   |-- largest_us_companies.csv            # Raw extracted data
|   |-- largest_us_companies_cleaned.csv    # Cleaned and transformed data
|
|-- scripts/
|   |-- extract.py                          # Step 1 - Web scraping script
|
|-- transform.ipynb                         # Step 2 - Data cleaning notebook
|-- load_dashboard.py                       # Step 3 - Dash dashboard app
|-- requirements.txt                        # Python dependencies
|-- README.md                               # You are here
```

---

## Getting Started

### Prerequisites

- **Python 3.8+**
- **pip** (Python package manager)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

<details>
<summary>Or install individually</summary>

```bash
pip install pandas requests plotly dash dash-bootstrap-components lxml scikit-learn
```

</details>

### 2. Extract Data

```bash
python scripts/extract.py
```

This scrapes the Wikipedia page and saves `largest_us_companies.csv` into the `data/` directory.

### 3. Transform Data

Open **`transform.ipynb`** in Jupyter Notebook or JupyterLab and run all cells.
This produces `largest_us_companies_cleaned.csv` with:

- Revenue growth converted from string percentages to float
- Data validation and quality checks
- Missing value analysis

### 4. Launch the Dashboard

```bash
python load_dashboard.py
```

Open **[http://127.0.0.1:8050](http://127.0.0.1:8050)** in your browser to explore the dashboard.

---

## Dashboard Controls

| Control | Description |
|---------|-------------|
| **Industry Dropdown** | Multi-select filter -- choose one or more industries (defaults to "All") |
| **Top N Slider** | Adjust how many top companies to display (5 to 50) |
| **Revenue Growth Range** | Filter companies by revenue growth percentage (-50% to +100%) |

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3** | Core language |
| **pandas** | Data manipulation and analysis |
| **requests** | HTTP requests for web scraping |
| **lxml** | HTML parsing backend |
| **Plotly** | Interactive chart visualizations |
| **Dash** | Web application framework |
| **Dash Bootstrap Components** | Responsive UI layout and dark theme |
| **scikit-learn** | Data processing utilities |
| **Jupyter Notebook** | Interactive data transformation |

---

## Key Insights

- The dataset covers the **top 100 largest US companies** by revenue
- Industries represented include **Retail, Technology, Healthcare, Petroleum**, and more
- Revenue growth varies significantly -- from large declines to rapid expansion
- Major HQ locations cluster around **California, Texas, Arkansas, and Washington**

---

## How the ETL Pipeline Works

```
+---------------+      +-----------------+      +------------------+
|  EXTRACT      |      |  TRANSFORM      |      |  LOAD            |
|               | ---> |                 | ---> |                  |
|  Wikipedia    |      |  Jupyter        |      |  Plotly Dash     |
|  Web Scrape   |      |  Notebook       |      |  Dashboard       |
|               |      |                 |      |                  |
|  extract.py   |      |  transform.     |      |  load_           |
|               |      |  ipynb          |      |  dashboard.py    |
+---------------+      +-----------------+      +------------------+
       |                      |                        |
    Raw CSV             Cleaned CSV           Interactive App
```

---

## Author

**Karl Almonte**
