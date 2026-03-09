# 🚨 AI Fraud Monitoring Dashboard

A real-time fraud detection and monitoring system built with Python, Dash, Plotly, and Machine Learning–ready architecture to simulate how modern fintech companies monitor fraudulent transactions.

This project demonstrates end-to-end fraud analytics, including:

* Real-time transaction monitoring

* Fraud risk scoring visualization

* Fraud network detection

* Geographic fraud analysis

* Live fraud alert simulation

* Interactive analytics dashboard

The system mimics the type of internal fraud intelligence tools used by companies like PayPal, Stripe, Visa, and banks.

## 🖥 Dashboard Preview

The system includes multiple monitoring panels:

### 📊 Fraud Monitoring Dashboard

* Transaction trends

* Fraud risk distributions

* Device fingerprint analysis

* Payment method analysis

* Fraud risk movement animation

* Top suspected customers

### 🧠 Fraud Analytics

* AI Fraud Risk Gauge

* Fraud Risk Scatter Visualization

* Fraud Score Distribution

* Fraud Level Distribution

* Fraud Transaction Distribution

### 🌍 Fraud Intelligence

* Global Fraud Heatmap

* Fraud Network Graph (detect fraud rings)

* Live Fraud Alert Feed

### 🔍 Transaction Monitoring

* Real-time transaction timeline

* Searchable transaction database

* Risk-level filtering

## ⚡ Key Features
### Real-Time Fraud Monitoring

The dashboard simulates live fraud transactions every 30 seconds.

dcc.Interval(
    id="dashboard-refresh",
    interval=30 * 1000
)

New transactions are automatically generated and pushed into the dashboard.

### Fraud Network Detection

The system builds a network graph of suspicious users to detect fraud rings.

Example connections:

* Shared devices

* Similar transaction patterns

* Risk-level correlations

#### Built using:

* networkx
* plotly
* Global Fraud Heatmap

Displays fraud activity by country, helping analysts identify geographic fraud hotspots.

### AI Fraud Risk Visualization

* Includes multiple fraud scoring visualizations:

* Risk Scatter Plot

* Risk Score Distribution

* Risk Level Donut

* AI Fraud Risk Gauge

* Live Fraud Alerts

* Simulates real-time alerts triggered by high-risk transactions.

Example alert:

🚨 HIGH RISK TRANSACTION

User: 7281
Amount: $2,450
Device: Shared Device
Risk Score: 0.92
Location: Eastern Europe
🏗 System Architecture

#### The project uses a modular architecture similar to production analytics platforms.

fraud-monitoring-dashboard
│
├── app.py
│
├── data
│   └── load_data.py
│
├── charts
│   ├── fraud_charts.py
│   ├── fraud_network.py
│   └── fraud_heatmap.py
│
├── components
│   ├── sidebar.py
│   ├── kpi_cards.py
│   ├── fraud_alerts.py
│   └── calendar_filters.py
│
├── pages
│   ├── dashboard.py
│   ├── analytics.py
│   └── transactions.py
│
├── simulation
│   └── fraud_stream.py
│
└── fraud_monitoring.db
## 📊 Technology Stack
* Backend

* Python

* Pandas

* SQLite

* Visualization

* Plotly

* Dash

* Dash Bootstrap Components

* Graph Analysis

* NetworkX

* Simulation

* Random fraud transaction generator

## 📈 Fraud Analytics Techniques Demonstrated

This project demonstrates several real-world fraud analytics concepts:

* Technique	Purpose
* Risk Scoring	Identify suspicious transactions
* Device Fingerprinting	Detect multi-account fraud
* Network Analysis	Detect fraud rings
* Geo Risk Mapping	Identify fraud hotspots
* Real-Time Monitoring	Detect fraud instantly
## 🚀 Installation

* Clone the repository:

git clone https://github.com/Frank080811/FRAUD-ANALYTICS-DASHBOARD/tree/main
* cd fraud-monitoring-dashboard

* Create environment:

python -m venv fraud_env
source fraud_env/bin/activate

* Install dependencies:

pip install -r requirements.txt

Required packages include:

dash
plotly
pandas
networkx
dash-bootstrap-components
dash-iconify
## ▶ Running the Dashboard

* Start the application:

python app.py

Open your browser:

http://127.0.0.1:8050
## 📡 Real-Time Simulation

The system simulates incoming fraud transactions every 30 seconds.

The generator creates new transactions with:

* Random users

* Payment methods

* Device fingerprints

* Fraud risk scores

* Geographic locations

This simulates live fraud monitoring systems used in fintech platforms.

## 🧠 Future Improvements

Possible upgrades:

* Machine Learning Fraud Model

* Graph-based fraud ring detection

* Real-time Kafka streaming pipeline

* Credit card anomaly detection

* Device fingerprint clustering

* Fraud prediction API

## 👨‍💻 Author: Frank Sarfo

## ⭐ Why This Project Matters

* Financial institutions lose over $40 billion annually to fraud.

Systems like this help organizations:

1. Detect fraud earlier

2. Investigate suspicious networks

3. Monitor global fraud patterns

4. Respond to threats in real time