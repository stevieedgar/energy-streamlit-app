# Energy Streamlit App

## Description
This project analyzes and predicts energy consumption from raw data.  
It includes data preprocessing, exploratory data analysis, training a Random Forest model, and an interactive interface via Streamlit.

---

## Project Structure
- `nettoyage.py` : Merges and preprocesses raw data.
- `eda_visualisation.py` : Exploratory data analysis and visualizations.
- `train_model.py` : Trains the Random Forest model.
- `app_demo.py` : Interactive Streamlit prototype.
- `rf_model_energy.pkl` : Saved trained model.
- `donnees_propres.csv` : Cleaned data.
- `.gitignore` : Files to ignore in Git.

---

## Requirements
- Python 3.9+
- Python libraries:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit
