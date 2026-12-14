# DataFlow ETL Pipeline

A Python-based ETL project designed to simulate a practical data engineering workflow. It extracts raw data from CSV files, applies data cleaning and validation processes, and loads reliable datasets into Microsoft SQL Server for further analysis.

## Project Overview

DataFlow ETL demonstrates how raw business data can be transformed into structured and reliable information using Python and SQL.

The project handles three main datasets: Customers, Products, and Sales.

### Pipeline Stages

1. **Extract:** Read raw datasets from CSV files using Pandas.
2. **Transform:** Clean data, handle missing values, and standardize formats.
3. **Validate:** Apply data quality rules and detect invalid records.
4. **Separate:** Store rejected records for further inspection.
5. **Load:** Insert validated data into Microsoft SQL Server.
6. **Analyze:** Run SQL queries to generate useful business insights.

## Technologies Used

- Python
- Pandas
- PyODBC
- Microsoft SQL Server
- SQL
- SQL Server Management Studio (SSMS)
- Git & GitHub

## Project Structure

```text
dataflow-etl/
│
├── data/
│   ├── raw/
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   └── sales.csv
│   └── processed/
│
├── database/
│   ├── schema.sql
│   └── analysis.sql
│
├── reports/
│   └── invalid_records.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

## Data Quality & Validation

The pipeline applies different validation rules to ensure data consistency.

### Customers
- Standardize city names.
- Handle missing city values.
- Validate email formats.
- Identify and separate invalid customer records.

### Products
- Standardize product names and categories.
- Check for negative or invalid prices.
- Exclude records that fail validation.

### Sales
- Standardize date formats.
- Validate transaction dates.
- Check for negative quantities.
- Verify customer and product references.

## Rejected Records Report

Records that fail validation are exported into a separate report:

```text
reports/invalid_records.csv
```

This report helps identify data quality issues and makes it easier to review rejected records.

## SQL Server Integration

Clean datasets are loaded into Microsoft SQL Server.

The database contains three main tables:

- `customers`
- `products`
- `sales`

Database table definitions are available in:

```text
database/schema.sql
```

## Business Analysis

After loading the data, SQL queries can be used to explore business performance, including:

- Total Sales and Revenue.
- Revenue by Branch.
- Best-Selling Products.
- Product Performance.
- Customer Purchase Analysis.
- Average Order Value.
- Sales Quantity by Branch.
- Customer Distribution by City.

SQL analysis scripts are available in:

```text
database/analysis.sql
```

## Getting Started

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd dataflow-etl
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure SQL Server

- Create the database in SQL Server.
- Open `database/schema.sql` using SSMS.
- Execute the SQL script.
- Configure your database connection settings before running the pipeline.

### 6. Execute the Pipeline

```bash
python -m src.main
```

## Future Enhancements

Some possible improvements for the project include:

- Incremental Data Loading.
- Advanced Logging and Error Handling.
- Environment-based Configuration.
- Unit Testing.
- Docker Integration.
- Automated ETL Scheduling.
- Power BI Dashboard Integration.

