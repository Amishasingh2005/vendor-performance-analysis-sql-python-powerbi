# 📊 Vendor Performance Analysis – Retail Inventory & Sales

> Analyzing vendor efficiency and profitability to support strategic purchasing and inventory decisions using **SQL, Python, and Power BI**.

---

# 📑 Table of Contents

- [Overview](#overview)
- [Business Problem](#business-problem)
- [Dataset](#dataset)
- [Tools & Technologies](#tools--technologies)
- [Project Structure](#project-structure)
- [Data Cleaning & Preparation](#data-cleaning--preparation)
- [Exploratory Data Analysis (EDA)](#exploratory-data-analysis-eda)
- [Research Questions & Key Findings](#research-questions--key-findings)
- [Dashboard](#dashboard)
- [How to Run This Project](#how-to-run-this-project)
- [Final Recommendations](#final-recommendations)
- [Author & Contact](#author--contact)

---

# Overview

This project evaluates vendor performance and retail inventory dynamics to generate actionable business insights. The complete analytics pipeline includes data extraction, transformation, cleaning, exploratory analysis, statistical validation, and dashboard creation.

The objective is to help businesses optimize purchasing decisions, improve vendor relationships, reduce inventory costs, and maximize profitability through data-driven insights.

---

# Business Problem

Effective inventory and vendor management are critical in the retail industry. This project aims to answer important business questions such as:

- Identify underperforming brands requiring pricing or promotional improvements.
- Determine vendor contribution to total sales and profit.
- Analyze purchasing efficiency and bulk order savings.
- Detect inventory turnover issues and unsold stock.
- Compare vendor profitability using statistical analysis.
- Support strategic purchasing decisions through data analytics.

---

# Dataset

The project uses multiple CSV files containing retail sales and inventory information.

Main datasets include:

- Sales Data
- Purchases Data
- Purchase Prices
- Vendor Information
- Invoice Purchases
- Inventory Beginning
- Inventory Ending

After loading the raw datasets, SQL summary tables were created for analysis.

---

# 🛠 Tools & Technologies

| Tool | Purpose |
|------|----------|
| SQL | Data Extraction, Joins, CTEs, Views, Filtering |
| Python | Data Cleaning & Analysis |
| Pandas | Data Manipulation |
| NumPy | Numerical Analysis |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Visualization |
| SciPy | Hypothesis Testing |
| Power BI | Interactive Dashboard |
| Git & GitHub | Version Control |

---

# 📂 Project Structure

```text
vendor-performance-analysis/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── sales.csv
│   ├── vendors.csv
│   ├── purchases.csv
│   ├── inventory.csv
│   └── purchase_prices.csv
│
├── notebooks/
│   ├── exploratory_data_analysis.ipynb
│   └── vendor_performance_analysis.ipynb
│
├── scripts/
│   ├── ingestion_db.py
│   ├── get_vendor_summary.py
│  
│
├── dashboard/
│   └── vendor_powerbi.pbix
│
├── images/
│   └── dashboard.png
```

---

# 🧹 Data Cleaning & Preparation

The following preprocessing steps were performed before analysis:

- Removed duplicate records
- Handled missing values
- Standardized column names
- Converted data types
- Merged multiple datasets
- Created vendor summary tables
- Removed invalid transactions
- Filtered records having:

  - Gross Profit = 0
  - Profit Margin = 0
  - Sales Quantity = 0

- Created aggregated metrics for vendor-level analysis
- Prepared cleaned dataset for Power BI visualization

---
# 📈 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand sales trends, vendor performance, inventory movement, and profitability.

The analysis focused on:

- Vendor-wise sales performance
- Brand-wise profitability
- Purchase vs Sales comparison
- Inventory turnover
- Gross Profit distribution
- Profit Margin analysis
- Bulk purchasing impact
- Unsold inventory analysis
- Top & Bottom performing vendors
- Statistical comparison of vendor performance

---

# 📊 Research Questions & Key Findings

## 1️⃣ Which vendors contribute the highest sales?

### Insight

- A small group of vendors contributes the majority of total sales.
- The Top 10 vendors generate nearly **65%** of overall business revenue.
- Business revenue is highly concentrated among a few vendors.

### Recommendation

Focus on strengthening relationships with top-performing vendors while reducing dependency by improving other vendor partnerships.

---

## 2️⃣ Which brands are underperforming?

### Insight

Several brands have:

- Low sales quantity
- Low gross profit
- Low inventory movement

These brands occupy warehouse space without generating sufficient revenue.

### Recommendation

- Review pricing strategy.
- Increase promotional campaigns.
- Consider discontinuing consistently poor-performing brands.

---

## 3️⃣ Does bulk purchasing reduce unit purchase cost?

### Insight

Bulk purchasing significantly lowers purchase price per unit.

High-volume purchase orders receive better vendor discounts compared to low-volume orders.

### Recommendation

Increase purchase quantities for fast-moving products whenever possible to improve procurement efficiency.

---

## 4️⃣ Which vendors generate the highest profit?

The analysis shows that a limited number of vendors contribute the majority of total profit.

These vendors consistently maintain:

- High Sales
- Healthy Gross Profit
- Strong Profit Margin
- Better Inventory Movement

### Recommendation

Prioritize these vendors for future purchasing decisions and long-term business partnerships.

---

## 5️⃣ Is there excess inventory?

Inventory analysis identified products with:

- Low sales
- High stock availability
- Slow inventory turnover

These products increase holding costs and reduce warehouse efficiency.

### Recommendation

- Launch clearance offers.
- Bundle slow-moving products.
- Reduce future purchase quantities.

---

## 6️⃣ Sales vs Purchases Analysis

Sales and purchase values were compared to understand inventory utilization.

### Key Observation

Some products were purchased in large quantities but generated comparatively lower sales.

This indicates:

- Overstocking
- Slow demand
- Poor inventory planning

---

## 7️⃣ Gross Profit Analysis

Gross Profit was calculated using:

Gross Profit = Sales Value − Purchase Cost

### Observation

High revenue does not always translate into high profitability.

Several vendors generate strong sales but maintain relatively low profit margins due to higher procurement costs.

---

## 8️⃣ Profit Margin Analysis

Profit Margin (%) was calculated for every vendor.

### Observation

Some vendors maintain consistently higher margins despite lower sales volume.

### Recommendation

Future purchasing strategies should evaluate both revenue and profitability instead of sales alone.

---

# 📌 Key Business Insights

✔ Top vendors contribute the majority of business revenue.

✔ Bulk purchasing improves procurement efficiency.

✔ Several brands require pricing or marketing optimization.

✔ Inventory turnover varies significantly across brands.

✔ Vendor profitability differs despite similar sales volumes.

✔ Data-driven purchasing decisions can significantly improve profit.

---

# 📊 Statistical Analysis

To validate business findings, statistical testing was performed.

### Methods Used

- Descriptive Statistics
- Correlation Analysis
- Distribution Analysis
- Hypothesis Testing (SciPy)

These analyses helped verify whether observed differences in vendor performance were statistically significant rather than random.

---

# 📉 Power BI Dashboard

The final dashboard provides an interactive overview of vendor performance.

### Dashboard includes:

- Total Sales
- Total Purchases
- Gross Profit
- Profit Margin
- Top Vendors
- Top Brands
- Inventory Value
- Unsold Stock
- Purchase Contribution
- Sales Trend
- Vendor Comparison
- Brand Analysis

> **📷 Dashboard Preview**


```text
images/vendor_dashboard.png
```

---
# ▶️ How to Run This Project

Follow these steps to run the project on your local machine.

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/vendor-performance-analysis.git
```

## 2. Navigate to the Project Folder

```bash
cd vendor-performance-analysis
```

## 3. Create a Virtual Environment (Optional)

```bash
python -m venv env
```

### Activate the Virtual Environment

#### Windows

```bash
env\Scripts\activate
```

#### macOS / Linux

```bash
source env/bin/activate
```

---

## 4. Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## 5. Configure Database

Update your database credentials inside the configuration file.

Example:

```python
host = "localhost"
database = "vendor_db"
user = "root"
password = "your_password"
```

---

## 6. Load the Dataset

Run the ingestion script.

```bash
python ingestion_db.py
```

---

## 7. Generate Vendor Summary

```bash
python get_vendor_summary.py
```
---

## 9. Open Power BI Dashboard

Open the following file:

```text
dashboard/vendor_performance_dashboard.pbix
```

Refresh the data source if required.

---

# 📊 Dashboard Preview

> Add your dashboard screenshots below.

## Executive Dashboard

```markdown
![Executive Dashboard](images/vendor_dashboard1.png)
```

---

## Vendor Analysis

```markdown
![Vendor Analysis](images/vendor_dashboard2.png)
```

---

## Inventory Analysis

```markdown
![Inventory Analysis](images/vendor_dashboard3.png)
```

---

## Profit Analysis

```markdown
![Profit Analysis](images/vendor_dashboard4.png)
```

---

# 💡 Business Recommendations

Based on the analysis, the following recommendations are suggested:

### ✅ Strengthen Relationships with Top Vendors

Top-performing vendors contribute a significant portion of total revenue and profit. Building long-term partnerships with these vendors can improve pricing and supply reliability.

---

### ✅ Optimize Underperforming Brands

Brands with consistently low sales and low profit should be reviewed. Pricing adjustments, targeted promotions, or product discontinuation should be considered.

---

### ✅ Increase Bulk Purchasing for High-Demand Products

Bulk purchases help reduce the unit purchase cost and improve profit margins. Procurement strategies should focus on fast-moving products.

---

### ✅ Reduce Excess Inventory

Products with slow inventory turnover increase holding costs. Regular inventory reviews and clearance strategies can help optimize warehouse space.

---

### ✅ Focus on Profitability Alongside Sales

High sales do not always result in high profits. Vendor performance should be evaluated using both revenue and profit margin.

---

### ✅ Monitor Inventory Turnover

Implement continuous monitoring of inventory movement to identify slow-moving products and avoid overstocking.

---

# 🚀 Future Enhancements

Future improvements that can enhance this project include:

- Real-time dashboard updates
- Sales forecasting using Machine Learning
- Demand prediction models
- Automated ETL pipelines
- Email report automation
- Cloud database integration
- Interactive web dashboard using Streamlit
- Vendor risk analysis
- Customer segmentation
- Predictive inventory optimization

---

# 📚 Key Skills Demonstrated

### Data Analysis

- Data Cleaning
- Data Transformation
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Business Insight Generation

### SQL

- Complex Joins
- Common Table Expressions (CTEs)
- Window Functions
- Aggregate Queries
- Views
- Stored Procedures

### Python

- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Data Processing

### Power BI

- Interactive Dashboards
- DAX Measures
- KPIs
- Drill-through Reports
- Slicers
- Data Modeling

### Business Intelligence

- Vendor Performance Analysis
- Inventory Optimization
- Procurement Analysis
- Profitability Analysis
- Executive Reporting

---

# 📌 Conclusion

This project demonstrates an end-to-end retail analytics workflow using SQL, Python, and Power BI.

By integrating multiple datasets, performing comprehensive analysis, and building an interactive dashboard, the project provides actionable insights for improving vendor management, inventory planning, and overall business profitability.

The findings support data-driven decision-making and highlight opportunities to optimize purchasing strategies, reduce operational costs, and maximize profit.

---

# 👩‍💻 Author

**Amisha Singh**

**Aspiring Data Analyst | SQL | Python | Power BI | Excel**

### Connect with Me

- LinkedIn: https://www.linkedin.com/in/amisha-singh-0680a7312/
- GitHub: https://github.com/Amishasingh2005
- Email: amishasingh252005@gmail.com

---

# ⭐ If You Like This Project

If you found this project useful,

⭐ Star this repository

🍴 Fork this repository

📢 Share it with others

Thank you for visiting!

---

# 📄 License

This project is created for educational and portfolio purposes.

Feel free to use it for learning and personal projects.

© 2026 Amisha Singh. All Rights Reserved.