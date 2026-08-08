# # Flipkart Review Analytics: Grooming Market Competitive Intelligence Engine

## 📌 Project Overview
This project is an end-to-end data engineering and analytics pipeline built to extract, clean, and analyze consumer reviews from Flipkart's men's grooming and skincare product segments. By transforming raw, unformatted customer feedback into structured database entities, this engine provides actionable competitive intelligence on product performance, customer sentiment trends, and brand positioning.

---

## 🏗️ System Architecture
The data flows through a structured three-tier pipeline designed for high performance and clean data isolation:

1. **Extraction & Local Ingestion (Python):** 
   * Streams raw datasets chunk-by-chunk to optimize memory overhead.
   * Cleans text formats, handles null fields, drops duplicates, and normalizes numeric constraints.
2. **Data Warehousing & Transformation (PostgreSQL):**
   * Employs an optimized database schema structure (`schema.sql`).
   * Establishes B-Tree database indexes on critical lookup fields (`brand`, `category`) to ensure sub-second analytical query performance.
3. **Data Visualization (Tableau):**
   * Connects dynamically to the database engine to drive an executive-level market intelligence dashboard.

---

## 🛠️ Tech Stack & Environment
* **Language:** Python 3.x
* **Libraries:** `pandas`, `sqlalchemy`, `psycopg2-binary`
* **Database Engine:** PostgreSQL
* **BI Platform:** Tableau Desktop (Packaged Workbook: `.twbx`)

---

## 📁 Repository Structure
```text
flipkart_review_analytics/
│
├── 📁 data/
│   ├── 📁 01_raw/                 # Unprocessed source data (flipkart_reviews.csv)
│   └── 📁 02_processed/           # Output of the Python cleaning pipeline
│
├── 📁 scripts/
│   └── 📁 python/
│       ├── 01_extract_clean.py    # Data cleaning and tokenization framework
│       └── 02_push_to_db.py       # SQL database migration engine
│
├── 📁 dashboards/
│   └── project_dashboard.twbx     # Final Tableau workbook
│
├── 📁 docs/
│   └── data_dictionary.md         # Explaining dataset schemas and columns
│
├── 📁 logs/                       # Automated runtime execution logs
├── schema.sql                     # Production database DDL layout code
├── requirements.txt               # Project dependency package blueprint
└── README.md                      # This project portfolio front page


Execution Guide
1. Environment Initialization
Install the necessary analytical processing engines using pip:
pip install -r requirements.txt

2. Database Schema Setup
Execute the initialization code inside schema.sql via pgAdmin or your terminal to provision the target database tables and analytical indexes.

3. Run the ETL Pipeline
Execute the Python modules to clean and push data to your local warehouse instance:
python scripts/python/01_extract_clean.py
python scripts/python/02_push_to_db.py

4. Analytical Reporting
Open the .twbx workbook inside the dashboards/ folder to explore consumer trends, top-performing product categories, and sentiment breakdowns.
