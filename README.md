# Energy Streamlit App

## Description
Ce projet permet d’analyser et de prédire la consommation énergétique à partir de données brutes.  
Il inclut le prétraitement des données, l’analyse exploratoire, l’entraînement d’un modèle Random Forest, et une interface interactive via Streamlit.

---

## Structure du projet
- `nettoyage.py` : Fusion et prétraitement des données brutes.
- `eda_visualisation.py` : Analyse exploratoire et graphiques.
- `train_model.py` : Entraînement du modèle Random Forest.
- `app_demo.py` : Prototype interactif (Streamlit).
- `rf_model_energy.pkl` : Modèle entraîné sauvegardé.
- `donnees_propres.csv` : Données traitées.
- `.gitignore` : Fichiers à ignorer dans Git.

---

## Prérequis
- Python 3.9+
- Bibliothèques Python :
```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit
