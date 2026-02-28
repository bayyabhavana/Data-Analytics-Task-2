# 📘 Data Dictionary – Task 2 (EDA & Business Intelligence)

## 📂 Dataset Name:
cleaned_sales_data.csv

This dataset was cleaned and prepared in Task-1 and used for Exploratory Data Analysis in Task-2.

---

## 📊 Column Details

| Column Name       | Description | Data Type | Business Relevance |
|------------------|------------|-----------|--------------------|
| Customer_ID      | Unique identifier for each customer | String | Helps track individual customers |
| Customer_Name    | Name of the customer | String | Customer identification |
| Date_of_Birth    | Customer birth date | Date | Used to calculate age |
| Gender           | Gender of customer (Male/Female) | String | Used for demographic analysis |
| Product          | Product purchased | String | Used to analyze product performance |
| Purchase_Amount  | Amount spent per transaction | Float | Used to calculate revenue |
| Purchase_Date    | Date of transaction | Date | Used for time-based trend analysis |
| Customer_Age     | Age of customer (derived from DOB) | Integer | Used for segmentation analysis |
| Age_Group        | Customer segment (Young <30, Adult ≥30) | String | Used for customer segmentation |

---

## 🧮 Derived Columns (Feature Engineering)

### Customer_Age
- Calculated from Date_of_Birth
- Formula:
  Current Year – Birth Year

### Age_Group
- Young: Age < 30
- Adult: Age ≥ 30

---

## 📈 Business Usage of Dataset

This dataset supports:
- Revenue analysis
- Customer segmentation
- Product performance analysis
- Demographic insights
- Time-based sales trend analysis

---

## ✅ Data Status

- Missing values handled
- Duplicate records removed
- Date formats standardized
- Gender values standardized
- Feature engineering completed

Dataset is fully cleaned and analysis-ready.
