
# ⛽ Natural Gas Price Forecast Dashboard

A professional **Streamlit dashboard** for analyzing, visualizing, and forecasting natural gas prices. This project was developed as part of the **JPMorgan Chase & Co. Quantitative Research Virtual Experience Program** and demonstrates data analysis, forecasting, and interactive dashboard development using Python.

---

## 📌 Overview

The dashboard loads historical natural gas prices, performs exploratory data analysis, calculates key performance indicators (KPIs), estimates prices for any selected date using interpolation with seasonal adjustment, and provides a one-year forecast. Interactive visualizations and filters make it easy to explore market trends.

---

## 🚀 Features

- 📊 Interactive KPI Dashboard
- 📈 Historical Price Trend Analysis
- 🔮 Natural Gas Price Prediction
- 📅 One-Year Forecast
- 📉 Monthly & Yearly Trend Analysis
- 🌍 Seasonality Analysis
- 📦 Rolling Average Analysis
- 📊 Price Distribution Histogram
- 📌 Quarterly Performance Analysis
- 📍 Scatter Plot Visualization
- 📋 Searchable Dataset Explorer
- 📥 Export Filtered Data as CSV
- 📄 Download Summary Report
- 🎛 Interactive Sidebar Filters
- ⚡ Fast Performance using Streamlit Caching

---

## 📊 Dashboard KPIs

- Total Records
- Average Price
- Maximum Price
- Minimum Price
- Median Price
- Latest Price
- Price Change
- Percentage Change
- Volatility
- Variance
- Forecast Horizon

---

## 📈 Visualizations

- Historical Price Trend
- Historical vs Forecast Comparison
- Monthly Average Prices
- Yearly Average Prices
- Rolling Average Trend
- Monthly Seasonality
- Quarterly Analysis
- Price Distribution Histogram
- Box Plot
- Scatter Plot
- Area Chart
- Interactive Time Series

---

## 🧠 Forecasting Method

The prediction model performs:

- Data preprocessing
- Date interpolation
- Seasonal adjustment using monthly averages
- One-year future forecasting
- Price estimation for any selected date

---

## 📂 Project Structure

```text
Natural_Gas_Dashboard/
│
├── app.py
├── utils.py
├── analytics.py
├── predictor.py
├── charts.py
├── Nat_Gas.csv
├── requirements.txt
└── README.md
```

---

## 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- SciPy

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Natural_Gas_Dashboard.git
```

Move into the project directory:

```bash
cd Natural_Gas_Dashboard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open your browser and navigate to:

```
http://localhost:8501
```

---

## 📁 Dataset

The project uses monthly natural gas market prices provided in the JPMorgan Quantitative Research Virtual Experience.

Dataset Period:

- **October 2020**
- **September 2024**

The dashboard also generates a **12-month forecast** beyond the available historical data.

---

## 📊 Dashboard Sections

### 🏠 Overview

- KPI Cards
- Dataset Summary

### 📈 Analytics

- Historical Trends
- Monthly & Yearly Analysis
- Rolling Average
- Distribution Analysis

### 🔮 Forecasting

- Price Estimation
- Future Forecast
- Seasonality Adjustment

### 📋 Data Explorer

- Search Records
- View Complete Dataset
- Download Filtered Data

---

## 🎯 Learning Outcomes

This project demonstrates:

- Time Series Analysis
- Data Visualization
- Forecasting Techniques
- Quantitative Research Concepts
- Statistical Analysis
- Streamlit Dashboard Development
- Financial Data Analytics

---

## 📸 Preview

The dashboard includes:

- 📊 KPI Cards
- 📈 Interactive Plotly Charts
- 🔮 Forecasting Panel
- 📋 Dataset Explorer
- 📥 Export Functionality
- 🎛 Sidebar Filters

---

## 🔮 Future Improvements

- Machine Learning Forecasting Models
- ARIMA / Prophet Forecasting
- Confidence Intervals
- Live Market Data Integration
- Real-Time API Support
- Portfolio Optimization Module
- PDF Report Generation
- Authentication System

---

## 👨‍💻 Author

**Rithvikesh**

Developed as part of the **JPMorgan Chase & Co. Quantitative Research Virtual Experience Program**, with additional enhancements including a professional Streamlit dashboard, forecasting module, and interactive analytics.

---

## 📄 License

This project is intended for educational and portfolio purposes.
