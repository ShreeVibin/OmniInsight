# OmniInsight — End-to-End Sales Data Analytics Project

## 1. Project Overview

OmniInsight is an end-to-end retail sales data analytics and business intelligence project developed using Python, SQL, SQLite, and Power BI.

The project analyzes retail sales data to identify business trends, evaluate profitability, understand customer behavior, and examine shipping performance.

It demonstrates the complete analytics workflow, starting with raw data exploration and cleaning, followed by exploratory data analysis, SQL-based business analysis, and interactive dashboard development.

## 2. Project Objectives

- Analyze overall sales, profit, and order performance.
- Identify top-performing and loss-making products.
- Evaluate sales and profitability across product categories.
- Compare business performance across geographical regions.
- Analyze customer segments and purchasing patterns.
- Examine shipping performance across different shipping modes.
- Identify relationships between discounts and profitability.
- Develop interactive dashboards to communicate business insights.

## 3. Tools and Technologies

| Technology | Purpose |
|---|---|
| Python 3.12 | Data analysis and preparation |
| Pandas | Data manipulation and analysis |
| SQL | Business analysis and querying |
| SQLite | Database management |
| SQLAlchemy | Database connection and data loading |
| Power BI | Interactive dashboard development |
| Excel / CSV | Data storage and reporting |
| Visual Studio Code | Development environment |

## 4. Project Structure

```text
OMNIINSIGHT/
│
├── data/
│   ├── raw/
│   │   └── superstore.csv
│   │
│   └── processed/
│       └── superstore_cleaned.csv
│
├── src/
│   ├── data_analysis.py
│   ├── eda.py
│   └── prepare_data.py
│
├── sql/
│   ├── load_data.py
│   ├── business_analysis.sql
│   └── omniinsight.db
│
├── powerbi/
│   └── OmniInsight.pbix
│
├── reports/
│   ├── category_analysis.csv
│   ├── regional_analysis.csv
│   ├── discount_analysis.csv
│   └── loss_product_analysis.csv
│
├── docs/
│
├── main.py
└── README.md
```

## 5. Dataset Description

The project uses the Sample Superstore retail dataset.

**Dataset details:**

- Total records: 9,994
- Total columns: 21
- Data format: CSV

The dataset contains information about:

- Order details and dates
- Customer information
- Product categories and sub-categories
- Sales and quantities
- Discounts and profits
- Shipping modes
- Geographical regions and states


## Dataset Source and Download

This project uses the Sample Superstore dataset, provided by Tableau for educational and analytical purposes.

**Official dataset source:**  
https://public.tableau.com/app/learn/sample-data

### Setup Instructions

1. Open the Tableau sample-data page.
2. Find and download the Superstore dataset in CSV format.
3. If the downloaded file has a different name, rename it to `superstore.csv`.
4. Place the file inside the project's `data/raw/` folder.

The expected file path is:

`data/raw/superstore.csv`

**Note:** The raw and processed datasets are excluded from this GitHub repository through `.gitignore`. Download the original dataset separately before running the project.


## 6. Project Workflow

### Phase 1: Data Loading and Exploration

- Loaded the raw CSV dataset using Pandas.
- Examined the number of rows and columns.
- Reviewed column names and data types.
- Explored the overall dataset structure.

### Phase 2: Data Cleaning and Preparation

- Converted Order Date and Ship Date into datetime format.
- Created Order Year and Order Month columns.
- Created Order Month Name.
- Calculated Shipping Days.
- Exported the cleaned dataset into the processed data folder.
- Preserved the original raw dataset.

### Phase 3: Exploratory Data Analysis (EDA)

Performed exploratory analysis to understand:

- Missing values and duplicate records.
- Overall sales, profit, and quantity.
- Category-wise business performance.
- Regional sales and profitability.
- Discount and profit patterns.
- Top-selling products.
- Loss-making products.

### Phase 4: SQL Business Analysis

Loaded the cleaned dataset into an SQLite database using Python and SQLAlchemy.

Performed 10 business analysis queries:

1. Overall business performance.
2. Category-wise sales and profit.
3. Regional performance.
4. Top 10 products by sales.
5. Loss-making products.
6. Discount analysis.
7. Monthly sales trends.
8. Shipping performance.
9. Customer segment analysis.
10. State-wise business performance.

### Phase 5: Power BI Dashboard Development

Developed four interactive dashboard pages.

**1. Sales Dashboard**

- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Profit Margin
- Monthly Sales Trend
- Sales by Category
- Profit by Category
- Profit by Region
- Profit by Sub-Category
- Region and Order Date slicers

**2. Shipping Analysis**

- Average Shipping Days by Shipping Mode
- Orders by Shipping Method

**3. Customer Analysis**

- Sales by Customer Segment
- Total Customers by Segment
- Profit by Customer Segment

**4. Product Analysis**

- Top 10 Products by Sales
- Top 10 Products by Profit
- Product-level performance table
- Category slicer


## 6. Dashboard Preview

### Sales Dashboard
![Sales Dashboard](docs/screenshots/sales_dashboard.png)

### Shipping Analysis
![Shipping Analysis](docs/screenshots/shipping_dashboard.png)

### Customer Analysis
![Customer Analysis](docs/screenshots/customer_dashboard.png)

### Product Analysis
![Product Analysis](docs/screenshots/product_dashboard.png)


## 7. Key Business Findings

### Overall Business Performance

| KPI | Result |
|---|---:|
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Total Quantity Sold | 37,873 |
| Overall Profit Margin | 12.47% |

### Category Performance

- Technology generated the highest category profit.
- Office Supplies also contributed significantly to overall profitability.
- Furniture recorded a relatively low profit margin of approximately 2.49%.

### Regional Performance

- West recorded the highest sales and profit.
- East was the second-highest region by sales.
- Central and South contributed to the remaining business performance.

### Discount Analysis

- Some higher discount groups recorded negative aggregate profits.
- The 70% and 80% discount groups showed particularly large aggregate losses.
- Discounting and profitability should be examined together when evaluating pricing decisions.

### Product Performance

- The Canon imageCLASS 2200 Advanced Copier was the highest-selling product.
- Some products recorded negative aggregate profits, highlighting potential areas for further investigation.

*Note: These are descriptive findings from the dataset. They do not establish that discounts alone caused losses.*

## 8. How to Run the Project


### Install Python Dependencies

Make sure Python 3 is installed.

From the project root directory, run:

```bash
py -m pip install -r requirements.txt
```


### Prerequisites

Install the following:

- Python 3.12 or compatible version
- Visual Studio Code
- Power BI Desktop

### Install Required Python Packages

Open the terminal in the project root directory and run:

```powershell
py -m pip install pandas sqlalchemy
```

### Run the Project

Run these commands from the project root directory.

**1. Prepare the cleaned dataset**

```bash
py src/prepare_data.py
```

**2. Run exploratory data analysis**

```bash
py src/eda.py
```

**3. Load data into the SQLite database**

```bash
py sql/load_data.py
```

The cleaned dataset will be saved in `data/processed/`, and the SQLite database will be created in `sql/`.


### Run the Python Scripts

Run the following commands from the project root directory:

**1. Explore the dataset**

```powershell
py src/data_analysis.py
```

**2. Perform exploratory data analysis**

```powershell
py src/eda.py
```

**3. Prepare and clean the dataset**

```powershell
py src/prepare_data.py
```

**4. Load cleaned data into SQLite**

```powershell
py sql/load_data.py
```

The SQLite database is created at:

```text
sql/omniinsight.db
```

### Run SQL Analysis

Open the SQLite database and execute the queries available in:

```text
sql/business_analysis.sql
```

### Open the Power BI Dashboard

Open:

```text
powerbi/OmniInsight.pbix
```

The Power BI report contains four dashboard pages for business analysis.

## 9. Project Deliverables

- Raw retail sales dataset.
- Cleaned and processed dataset.
- Python data analysis scripts.
- Exploratory data analysis reports.
- SQLite database.
- SQL business analysis queries.
- Exported CSV analysis reports.
- Interactive Power BI dashboard.

## 10. Skills Demonstrated

- Data loading and preparation
- Data cleaning
- Exploratory Data Analysis
- Python programming
- Pandas data manipulation
- SQL querying
- SQLite database management
- Data aggregation and analysis
- Business intelligence
- Power BI dashboard development
- Data visualization
- Business insight generation

## 11. Conclusion

OmniInsight demonstrates an end-to-end data analytics workflow using real-world retail sales data.

By combining Python, SQL, SQLite, and Power BI, the project transforms raw transactional data into structured analysis and interactive business dashboards.

The project highlights practical skills in data preparation, exploratory analysis, database querying, business intelligence, and data-driven decision-making.

---

**Project Name:** OmniInsight  
**Project Domain:** Retail Sales Analytics  
**Tools:** Python | Pandas | SQL | SQLite | SQLAlchemy | Power BI  
**Dataset Size:** 9,994 records
