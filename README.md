# 🛒 E-Commerce Sales Analysis Dashboard

## 📌 Project Overview
This end-to-end data analysis project analyzes a UK-based 
e-commerce dataset containing 500,000+ transactions. 
The goal is to uncover actionable business insights around 
revenue trends, top-performing products, and customer behavior 
using Python, SQL, and Power BI.

---

## 🎯 Objective
- Identify monthly and seasonal revenue trends
- Discover top 10 best-selling products by revenue
- Analyze revenue distribution across countries
- Understand customer purchasing patterns
- Build an interactive dashboard for business decision-making

---

## 🛠️ Tools & Technologies
| Tool | Purpose |
|---|---|
| Python (Pandas) | Data cleaning & transformation |
| Python (Matplotlib, Seaborn) | Exploratory Data Analysis (EDA) |
| SQL (SQLite) | Business queries & aggregations |
| Power BI | Interactive dashboard & visualization |
| GitHub | Version control & project hosting |

---

## 📂 Project Structure

ecommerce-sales-analysis/
│
├── data/
│   ├── ecommerce_data.csv          # Raw dataset
│   ├── ecommerce_cleaned.csv       # Cleaned dataset
│   ├── monthly_revenue.png         # EDA Chart 1
│   ├── top_products.png            # EDA Chart 2
│   ├── top_countries.png           # EDA Chart 3
│   └── top_customers.png           # EDA Chart 4
│
├── sql/
│   └── analysis_queries.sql        # All SQL queries
│
├── python/
│   ├── eda_analysis.py             # Cleaning + EDA code
│   └── load_sql.py                 # SQLite loader
│
├── dashboard/
│   └── sales_dashboard.pdf         # Power BI Dashboard
│
└── README.md


---

## 📊 Dataset Information
- **Source:** UCI Machine Learning Repository (via Kaggle)
- **Records:** 541,909 transactions
- **After Cleaning:** 397,884 records
- **Period:** December 2010 – December 2011
- **Region:** Primarily United Kingdom

---

## 🔍 Data Cleaning Steps
- Removed 135,080 rows with missing CustomerID
- Removed cancelled orders (InvoiceNo starting with 'C')
- Removed negative/zero quantity and unit price entries
- Created new `Revenue` column (Quantity × UnitPrice)
- Extracted `Month` and `Year` from InvoiceDate

---

## 📈 Key Insights
- 💰 **Total Revenue:** £8.91 Million
- 📦 **Total Orders:** 18,532
- 👥 **Total Customers:** 4,338
- 📅 **Peak Month:** November 2011 (holiday season surge)
- 🌍 **Top Country:** United Kingdom (85%+ of revenue)
- 🏆 **Top Product:** PAPER CRAFT, LITTLE BIRDIE by revenue

---

## 📉 EDA Charts
### Monthly Revenue Trend
![Monthly Revenue](data/monthly_revenue.png)

### Top 10 Products by Revenue
![Top Products](data/top_products.png)

### Revenue by Country
![Top Countries](data/top_countries.png)

### Top 10 Customers
![Top Customers](data/top_customers.png)

---

## 🗄️ SQL Analysis
Key business questions answered using SQL:
- Total revenue generated
- Monthly revenue breakdown
- Top 5 countries by revenue
- Top 10 best-selling products
- Repeat customers (ordered more than 5 times)

---

## 📊 Power BI Dashboard
Interactive dashboard featuring:
- KPI Cards (Revenue, Orders, Customers)
- Monthly Revenue Trend (Line Chart)
- Top 10 Products (Bar Chart)
- Revenue by Country (Column Chart)
- Dynamic slicers for Country and Year filtering

---

## 💡 Business Recommendations
1. **Stock up in October** to prepare for November revenue surge
2. **Focus marketing on UK** as it drives 85%+ of total revenue
3. **Promote top 10 products** aggressively — they drive majority of sales
4. **Retain repeat customers** with loyalty programs — they order 5+ times

---

## 👨‍💻 Author
**Abhishek**
- 🎯 Aspiring Data Analyst
- 🛠️ Skills: Python | SQL | Power BI | Excel
- 📧 abhishekkumar1131@gmail.com
- 💼 https://www.linkedin.com/in/abhishekkumar1131/

---

