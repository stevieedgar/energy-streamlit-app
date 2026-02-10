import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os

# 1. Chargement
path_projet = r'C:\Users\Stevie\Projet data'
df = pd.read_csv(os.path.join(path_projet, 'donnees_propres.csv'))

# 2. Sélection des Features (entrées) et de la Target (sortie)
# On exclut le Timestamp et l'ID de la VM pour l'entraînement
features = [
    'CPU_usage_mhz', 'CPU_usage_pct', 'Memory_usage_kb', 
    'Disk_read_throughput_kbs', 'Disk_write_throughput_kbs', 
    'Network_received_throughput_kbs', 'Network_transmitted_throughput_kbs'
]
X = df[features]
y = df['Power_Usage_Watts']

# 3. Division Train/Test (80% entraînement, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Début de l'entraînement du Random Forest (cela peut prendre 1-2 minutes)...")

# 4. Création et entraînement du modèle
# On limite n_estimators à 50 pour aller plus vite au début
model = RandomForestRegressor(n_estimators=50, max_depth=10, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# 5. Prédictions et Évaluation
y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("-" * 30)
print(f"RÉSULTATS DU MODÈLE :")
print(f"MAE (Erreur Moyenne) : {mae:.2f} Watts")
print(f"RMSE : {rmse:.2f} Watts")
print(f"Score R2 (Précision) : {r2:.4f}")

# 6. Importance des variables
importance = pd.DataFrame({'Feature': features, 'Importance': model.feature_importances_})
importance = importance.sort_values(by='Importance', ascending=False)
print("\nIMPORTANCE DES VARIABLES :")
print(importance)

# 7. Sauvegarde du modèle pour le prototype futur
joblib.dump(model, os.path.join(path_projet, 'rf_model_energy.pkl'))
print(f"\nModèle sauvegardé dans : {path_projet}")