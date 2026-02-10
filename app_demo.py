import streamlit as st
import pandas as pd
import joblib
import os

# Configuration de la page
st.set_page_config(page_title="AI Energy Predictor", layout="wide")

st.title("⚡ Prototype : Prédiction Énergétique des Serveurs Cloud")
st.write("Ce système utilise l'IA pour estimer la consommation électrique en temps réel à partir des métriques de performance.")

# 1. Chargement du modèle
path_projet = r'C:\Users\Stevie\Projet data'
model = joblib.load(os.path.join(path_projet, 'rf_model_energy.pkl'))

# 2. Interface de saisie
st.sidebar.header("Paramètres du Serveur")
cpu_pct = st.sidebar.slider("Usage CPU (%)", 0.0, 100.0, 20.0)
mem_kb = st.sidebar.number_input("Usage Mémoire (KB)", value=4000000)
disk_read = st.sidebar.number_input("Lecture Disque (KB/s)", value=100)
net_tx = st.sidebar.number_input("Réseau Sortant (KB/s)", value=50)

# 3. Prédiction
# On crée un DataFrame avec les mêmes colonnes que l'entraînement
input_data = pd.DataFrame([[0, cpu_pct, mem_kb, disk_read, 0, 0, net_tx]], 
                          columns=['CPU_usage_mhz', 'CPU_usage_pct', 'Memory_usage_kb', 
                                   'Disk_read_throughput_kbs', 'Disk_write_throughput_kbs', 
                                   'Network_received_throughput_kbs', 'Network_transmitted_throughput_kbs'])

prediction = model.predict(input_data)[0]

# 4. Affichage des résultats
col1, col2 = st.columns(2)

with col1:
    st.metric(label="Consommation Prédite", value=f"{prediction:.2f} Watts")
    
with col2:
    if prediction > 200:
        st.error("⚠️ Alerte : Consommation critique !")
    elif prediction > 150:
        st.warning("⚡ Consommation modérée.")
    else:
        st.success("✅ Consommation optimale.")

# Graphique de jauge simple
st.progress(min(int(prediction)/300, 1.0))