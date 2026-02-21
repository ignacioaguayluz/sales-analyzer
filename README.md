# 📊 Sales Analyzer

A modular Python project for analyzing sales data from CSV files.

This project reads, cleans, filters, and aggregates sales data using a clean and scalable architecture inspired by real-world data pipelines.

---

## 🚀 Features

- ✅ CSV file ingestion
- ✅ Data normalization (type conversion & validation)
- ✅ Date range filtering
- ✅ Aggregation of total sales by product
- ✅ Custom exception handling
- ✅ Modular and maintainable architecture

---

## 🏗 Project Structure
sales-analyzer/
│
├── sales_analyzer/│ 
│ ├── io.py
│ ├── normalization.py
│ ├── filters.py
│ ├── business.py
│ └── exceptions.py
│
├── main.py
├── ventas_ejemplo.csv
├── README.md
└── .gitignore

---

## 🔎 How It Works

The project follows a simple data pipeline structure:

1. **Read CSV data**
2. **Normalize and validate data types**
3. **Filter data by date range**
4. **Aggregate total sales per product**
5. **Display results**

This separation of concerns makes the system scalable and easy to maintain.

---

## 🧠 Architecture Overview

The system is divided into layers:

- **io.py** → Handles file reading
- **normalization.py** → Cleans and converts data types
- **filters.py** → Applies date filtering
- **business.py** → Contains aggregation logic
- **exceptions.py** → Custom domain errors
- **main.py** → Orchestrates the workflow

---

## ▶️ How to Run

Make sure you are inside the project root directory.

```bash
python main.py

---

🛠 Technologies Used
Python 3
csv module
datetime module

---

🎯 Purpose
This project was built as part of a learning journey toward data engineering and analytics roles.
It demonstrates:
Data validation
Type conversion
Defensive programming
Modular design
Business logic separation

📄 License
This project is for educational purposes.