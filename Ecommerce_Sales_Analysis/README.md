# E-Commerce Sales Data Analysis

## 1. Project Overview

The E-Commerce Sales Data Analysis project focuses on analyzing retail sales data to identify business trends, understand customer purchasing patterns, and evaluate business performance.

The project uses Python for data cleaning and Exploratory Data Analysis (EDA), and Microsoft Power BI for creating an interactive dashboard.

## 2. Objectives

- Analyze overall sales and profit performance.
- Identify the best-performing product categories.
- Analyze regional sales and profit.
- Understand monthly sales trends.
- Study the relationship between discounts and profit.
- Create an interactive Power BI dashboard.

## 3. Tools and Technologies

- Python 3.12
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Microsoft Power BI
- Visual Studio Code

## 4. Dataset

**Dataset Name:** Sample Superstore Dataset

**Source:** Kaggle

https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

The dataset contains 9,994 records and 21 columns, including:

- Order ID
- Order Date
- Customer Name
- Segment
- Region
- Category
- Sub-Category
- Sales
- Quantity
- Discount
- Profit

## 5. Data Cleaning

The following data preparation steps were performed:

- Loaded the dataset using Pandas.
- Checked for missing values.
- Checked for duplicate records.
- Converted Order Date and Ship Date into datetime format.
- Saved the cleaned dataset as `cleaned_superstore.csv`.

**Data Cleaning Results:**
- Original records: 9,994
- Missing values: 0
- Duplicate records: 0
- Final records: 9,994

## 6. Exploratory Data Analysis

EDA was performed to understand the dataset and identify meaningful business insights.

### Business Metrics

| Metric | Result |
|---|---:|
| Total Sales | 2,297,200.86 |
| Total Profit | 286,397.02 |
| Total Orders | 5,009 |
| Total Customers | 793 |

### Analysis Performed

- Category-wise sales analysis.
- Category-wise profit analysis.
- Region-wise sales analysis.
- Monthly sales trend analysis.
- Discount and profit relationship analysis.
- Correlation analysis.
- Profit outlier detection.

## 7. Data Visualizations

Five visualizations were created using Python:

1. Sales by Category
2. Profit by Category
3. Sales by Region
4. Monthly Sales Trend
5. Discount vs Profit

The generated charts are stored in the `Visualizations` folder.

## 8. Key Findings

1. Technology recorded the highest category-wise sales.
2. The West region generated the highest regional profit.
3. November 2017 recorded the highest monthly sales, approximately 118,447.83.
4. Sales and profit showed a positive correlation of approximately 0.479.
5. Discount and profit showed a negative correlation of approximately -0.219.

## 9. Business Recommendations

1. Focus on high-performing product categories to improve sales.
2. Analyze discount strategies carefully because higher discounts may be associated with lower profits.
3. Study successful sales strategies in the West region and identify opportunities to improve other regions.
4. Monitor monthly sales trends to support better business planning.

## 10. Power BI Dashboard

An interactive dashboard was developed using Microsoft Power BI.

### KPI Cards
- Total Sales
- Total Profit
- Total Customers
- Total Orders

### Dashboard Visualizations
- Sales by Category
- Profit by Region
- Monthly Sales Trend
- Sales by Customer Segment

### Interactive Filters (Slicers)
- Region
- Category
- Segment
- Order Date

The dashboard helps users explore sales performance across different business dimensions.

## 11. Project Structure

```text
Ecommerce_Sales_Analysis/
│
├── Dataset/
│   ├── Sample - Superstore.csv
│   └── cleaned_superstore.csv
│
├── Python_Notebook/
│
├── Visualizations/
│   ├── 1_Sales_Category.png
│   ├── 2_Profit_Category.png
│   ├── 3_Sales_Region.png
│   ├── 4_Monthly_Sales.png
│   └── 5_Discount_Profit.png
│
├── PowerBI_Dashboard/
│   └── Ecommerce_Sales_Dashboard.pbix
│
├── Documentation/
│
├── main.py
└── README.md
```

## 12. How to Run the Project

1. Install Python.
2. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

3. Open the project folder in Visual Studio Code.
4. Make sure the dataset is available in the Dataset folder.
5. Run the Python script:

```bash
python main.py
```

6. Open the Power BI dashboard file using Microsoft Power BI Desktop.

## 13. Conclusion

This project demonstrates how Python and Power BI can be used together for data analysis and visualization. The analysis provides useful insights into sales, profit, customer behavior, product categories, and regional performance.

The project helped develop practical skills in data cleaning, exploratory data analysis, data visualization, and dashboard development.