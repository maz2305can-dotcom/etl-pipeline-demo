# ETL Pipeline Demo


This repository contains a simple **ETL pipeline** built in Python to demonstrate a medallion-style architecture (**Bronze → Silver → Gold**) for data engineering workflows.


The pipeline uses the **OpenWeather API** to fetch current weather data for Calgary, Canada. The data is then transformed and aggregated into curated datasets.


---


## 📂 Project Structure
```
├── data/
│ ├── bronze/ # Raw extracted data (JSON)
│ ├── silver/ # Cleaned & transformed data (Parquet)
│ └── gold/ # Aggregated & curated data (CSV)
├── pipeline.py # Main ETL script
└── README.md # Documentation
```


---


## ⚙️ Requirements
- Python 3.8+
- Packages: `requests`, `pandas`


Install dependencies:
```bash
pip install -r requirements.txt
```


*(Create `requirements.txt` with these lines if needed:)*
```
requests
pandas
```


---


## 🚀 Running the Pipeline


1. Replace the placeholder API key in `pipeline.py` with your own **OpenWeather API key**:
```python
API_KEY = "your_api_key_here"
```


2. Run the pipeline:
```bash
python pipeline.py
```


3. Outputs will be written to the `data/` folder:
- **Bronze** → `weather_raw.json`
- **Silver** → `weather_clean.parquet`
- **Gold** → `weather_summary.csv`


---


## 🧱 Medallion Architecture
- **Bronze Layer** → Raw extracted data, stored exactly as received from the API.
- **Silver Layer** → Cleaned and normalized data (flattened JSON into tabular format).
- **Gold Layer** → Aggregated and business-ready datasets (daily averages for reporting).


---


## 📊 Example Output (Gold Layer)
```csv
date,avg_temp,avg_humidity,avg_wind
2025-09-09,17.4,65,3.2
```


---


## ✨ Highlights
- Demonstrates an **end-to-end ETL flow** with Python.
- Applies **medallion data modeling principles**.
- Provides a foundation to extend into orchestration (Airflow, ADF) or governance frameworks.


---


## 🔗 References
- [OpenWeather API](https://openweathermap.org/api)
- [Medallion Architecture Principles](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/databricks/medallion)


---


👤 Author: Marcus Eberhardt
📧 maz2305@me.com
🔗 [LinkedIn](https://linkedin.com/in/marcus-eberhardt-1401886)
