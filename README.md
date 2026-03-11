# Crop Market - Agriculture Production Optimization Engine

## Overview
**Crop Market** (formerly AgriFlow) is a sophisticated automated system designed to optimize crop production by leveraging past crop data, weather trends, and soil properties to forecast the best crop for a specific area. This project has evolved into a comprehensive **Decision-Support Platform** for farmers, utilizing machine learning algorithms, live API integrations, and robust database backends to provide precise forecasts that can significantly enhance agricultural yields and profitability.

## Key Features & Agri-Intelligence Integrations

- **Machine Learning Powered Prediction:** Harnessed the power of machine learning algorithms (Logistic Regression) to provide accurate crop predictions. Input N, P, K, pH, and get a tailored crop and estimated timeline.
- **Location Intelligence:** Integrated an interactive Leaflet/OpenStreetMap map for pinning specific farm coordinates and Auto-Detect logic using Browser Geolocation.
- **Weather Forecast Engine:** Deterministic simulation engine combining APIs capable of predicting next-month weather and plotting 6-month trends seamlessly in the frontend.
- **Disease Alert Scanner:** Dynamic heuristic rule-engine measuring active weather data boundaries against thresholds for immediate leaf-blight and fungal risk alerts.
- **Profit Optimization Simulator:** Correlates expected crop yields with simulated live market pricing to advise on exact margins per acre over overhead costs.
- **Dynamic Nearby Markets:** Locative algorithm referencing global Lat/Lon inputs and applying the Haversine equation to build dynamic nearby trading mandis and localized prices.
- **Market Intelligence UI:** Dedicated Live Supply Chain analytical dashboards charting commodity trends, price hikes, and real-time trade volumes.
- **Farmer Data Collection:** Form pipelines enabling crowdsourced agronomic metric collection mapped straight to the internal datasets for organic model strengthening.
- **Multilingual Native Support:** Zero-reload architecture instantly flipping the entire web app interface to English, Hindi, or Telugu natively.
- **Automated Weather Background Tasks:** Leveraging `APScheduler` with native FastAPI context pipelines fetching rolling open-source weather summaries automatically every 5 hours.

## Technological Stack
- **Backend Infrastructure:** Python 3, `FastAPI`, `uvicorn`, `apscheduler`
- **Data Persistence:** `sqlite3` for live market trends, locations, and disease configurations.
- **Machine Learning Layer:** `scikit-learn`, `pandas`, `numpy`, `joblib`
- **Frontend Stack:** Vanilla JS, CSS3, `Chart.js`, `Leaflet.js`, `FontAwesome`

## Getting Started

1. Ensure Python 3.8+ is installed.
2. Install the necessary backend dependencies:
   ```bash
   pip install fastapi uvicorn scikit-learn pandas numpy apscheduler
   ```
3. Run the application from within the `backend` folder:
   ```bash
   cd backend
   python -m app.main
   ```
4. Access the fully responsive UI at `http://localhost:8000/`.

## Security & Reliability
- Error Handling via comprehensive backend models.
- Data encapsulation restricting untrusted direct writes absent `/api/` pipeline formatting.
- Interactive User Interfaces designed under the principle of minimal-click discoverability via asynchronous AJAX fetch mapping.
