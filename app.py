import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Ozone-Guard Dashboard", layout="wide")

# The exact path on your Legion 5
FILE_PATH = '/home/mona/projecr_ML/ozone_predictions_results.csv'

@st.cache_data
def load_data():
    if not os.path.exists(FILE_PATH):
        return pd.DataFrame()
    df = pd.read_csv(FILE_PATH)
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    return df.dropna(subset=['Date'])

df = load_data()

if not df.empty:
    st.title("🛡️ Ozone-Guard Dashboard")
    
    # Selection
    date_options = df['Date'].dt.strftime('%Y-%m-%d').unique().tolist()
    selected_date = st.selectbox("Select Date:", date_options)

    # Data Extraction
    row = df[df['Date'].dt.strftime('%Y-%m-%d') == selected_date].iloc[0]
    pred = row['Predicted_Ozone']

    # Color Logic
    color = "#28a745" if pred < 0.2 else "#ffc107" if pred < 0.4 else "#dc3545"
    
    # Display Card
    st.markdown(f"""
        <div style="background-color: {color}; padding: 40px; border-radius: 20px; text-align: center; color: white;">
            <h1>Predicted Ozone: {pred:.4f}</h1>
            <h3>Status: {"Safe" if pred < 0.2 else "Caution" if pred < 0.4 else "Danger"}</h3>
            <p>Date: {selected_date}</p>
        </div>
    """, unsafe_allow_html=True)
else:
    st.error("Data file not found or empty!")