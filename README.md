# 🛡️ Ozone-Guard: AI-Powered Environmental Intelligence

**Ozone-Guard** is an advanced environmental intelligence platform designed to monitor and predict ground-level ozone ($O_3$) concentrations. By integrating atmospheric science with state-of-the-art machine learning, the project transforms raw sensory data into a proactive safety dashboard.

---

## 📌 Table of Contents
- [Project Overview](#project-overview)
- [The Problem](#the-problem)
- [The Solution](#the-solution)
- [Key Features](#key-features)
- [Model Performance](#model-performance)
- [Tech Stack](#tech-stack)
- [Installation & Usage](#installation--usage)

---

## 📖 Project Overview
The project analyzes high-resolution historical data from monitoring stations across the **Houston, Galveston, and Brazoria (HGB)** regions (1998–2004). It focuses on two critical safety metrics:
1. **Peak 8-hour Ozone:** To analyze sustained exposure levels.
2. **Peak 1-hour Ozone:** To detect immediate toxic spikes in air quality.

## ⚠️ The Problem
Traditional air quality management relies on manual monitoring and retrospective analysis, leading to several bottlenecks:
* **Delayed Response:** Public health warnings are often issued **after** pollution spikes occur.
* **Heavy Expert Dependency:** Manual forecasting is time-consuming and requires significant human effort.
* **Resource Intensive:** Conventional studies are costly and lack real-time scalability.

## 💡 The Solution
Ozone-Guard solves this by using **AutoML Ensembles** via **AutoGluon** to automate the regression process. The system trains and blends multiple sophisticated algorithms into a **Weighted Ensemble**, transforming a reactive, expert-heavy task into an immediate, data-driven proactive system.

## 🚀 Key Features
* **Predictive Alerts:** Forecasts hazardous ozone levels before they impact public health.
* **Actionable Recommendations:** Provides specific guidance for sensitive groups (Children & Elderly).
* **Interactive Dashboard:** A professional UI built with Streamlit for environmental authorities to make data-driven decisions.

## 📊 Model Performance
The project achieved high-precision results using a **Weighted Ensemble** architecture:
* **Metric:** Root Mean Squared Error (RMSE)
* **Benchmark Score:** `0.1728`

> *Note: This low RMSE score indicates a high level of reliability in predicting continuous ozone values.*

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **ML Framework:** [AutoGluon](https://auto.gluon.ai/) (Ensemble Learning)
* **Dashboard:** Streamlit
* **Data Processing:** Pandas, NumPy
* **Visualization:** Matplotlib, Seaborn

---

## ⚙️ Installation & Usage

### 1. Requirements
Ensure you have the necessary libraries installed:
```bash
pip install autogluon streamlit pandas matplotlib seaborn