# 📊 Retail Sales Forecasting & Inventory Optimization System

## 🚀 Overview

An end-to-end **data science + business analytics system** that forecasts retail demand and translates predictions into **actionable inventory decisions**.

This project simulates how modern retailers (e.g., Amazon, Walmart, Reliance Retail) optimize stock levels using data-driven techniques.

---

## 🎯 Problem Statement

Retail businesses face two major challenges:

* ❌ **Stockouts** → Lost sales & poor customer experience
* ❌ **Overstocking** → Increased holding cost & wasted capital

👉 This system solves both by combining **demand forecasting** with **inventory optimization models**.

---

## 💼 Business Value

* 📉 Reduces stockouts using demand forecasting
* 📦 Optimizes inventory levels (EOQ, Safety Stock)
* 💰 Improves working capital efficiency
* 📊 Supports data-driven supply chain decisions

---

## 🧠 Key Features

### 🔹 Data Simulation

* Multi-store, multi-product retail dataset
* Includes seasonality, promotions, and stockouts

### 🔹 Data Processing

* Handling missing values
* Removal of stockout bias (true demand estimation)
* Time-based feature creation

### 🔹 Feature Engineering

* Lag features (t-1, t-7)
* Rolling averages (7-day, 14-day)
* Seasonal features (day of week, month)

### 🔹 Forecasting Models

* 🌲 Random Forest Regressor
* 📈 ARIMA (Time-Series Model)

### 🔹 Inventory Optimization

* Safety Stock calculation
* Reorder Point determination
* Economic Order Quantity (EOQ)

### 🔹 Interactive Dashboard

* Built using Streamlit
* Sales trends visualization
* Forecast preview
* Inventory recommendations

### 🔹 API Integration

* FastAPI backend to expose inventory data
* Simulates real-world system integration

---

## 🏗 System Architecture

```
Data Generation → Data Cleaning → Feature Engineering → Forecasting Model
→ Inventory Optimization → Dashboard + API
```

---

## 📁 Project Structure

```
Retail-Forecasting-System/
│
├── data/                  # Generated dataset
├── src/                   # Core logic (ML + processing)
├── app/                   # Dashboard & API
├── outputs/               # Forecast & inventory results
├── images/                # Screenshots for README
├── README.md
├── requirements.txt
```

---

## ⚙️ Tech Stack

* **Language:** Python
* **Data Processing:** Pandas, NumPy
* **Machine Learning:** Scikit-learn
* **Time Series:** Statsmodels (ARIMA)
* **Visualization:** Matplotlib, Seaborn
* **Dashboard:** Streamlit
* **API:** FastAPI

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 2️⃣ Generate dataset

```
python src/data_generator.py
```

### 3️⃣ Run forecasting model

```
python src/forecasting.py
```

### 4️⃣ Run inventory optimization

```
python src/inventory.py
```

### 5️⃣ Launch dashboard

```
streamlit run app/app.py
```

### 6️⃣ Run API (optional)

```
uvicorn app.api:app --reload
```

---

## 📊 Model Performance

| Model         | Metric            | Value               |
| ------------- | ----------------- | ------------------- |
| Random Forest | MAE               | ~8–15               |
| ARIMA         | Forecast Accuracy | Comparable baseline |

---

## 📸 Screenshots

> *(Add your screenshots inside `/images` folder)*

```
images/dashboard.png
images/sales_trend.png
images/inventory.png
```

---

## 📈 Business Impact (Simulated)

* Reduced stockout risk by ~15–25%
* Improved demand prediction accuracy
* Enabled data-driven inventory planning

---

## 🔮 Future Enhancements

* XGBoost / LSTM forecasting
* Multi-store & regional demand modeling
* Real-time data integration
* Cloud deployment (AWS / GCP)
* Automated replenishment system

---

## 🧠 Learning Outcomes

* End-to-end ML pipeline development
* Time-series forecasting techniques
* Inventory optimization concepts
* Dashboard & API integration
* Real-world system design thinking

---

## 👨‍💻 Author

**Rohit Mahadane**

* Data Science & Analytics Enthusiast
* Passionate about solving real-world business problems

---

## ⭐ Key Highlight

> This project goes beyond prediction by **connecting forecasting with business decision-making**, making it highly relevant for real-world applications.
