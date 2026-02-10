import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Chargement des données propres
path_projet = r'C:\Users\Stevie\Projet data'
df = pd.read_csv(os.path.join(path_projet, 'donnees_propres.csv'))

print(f"Données chargées : {df.shape}")

# 2. Création de la Matrice de Corrélation
plt.figure(figsize=(12, 8))
# On ne garde que les colonnes numériques pour la corrélation
cols_numeriques = df.select_dtypes(include=['float64', 'int64']).columns
correlation_matrix = df[cols_numeriques].corr()

sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Matrice de Corrélation des Métriques Serveurs")
plt.savefig(os.path.join(path_projet, 'correlation_matrix.png'))
print("Graphique 1 : Matrice de corrélation sauvegardée.")

# 3. Visualisation de la consommation d'une VM spécifique (ex: la première du fichier)
vm_id_test = df['VM_ID'].unique()[0]
vm_data = df[df['VM_ID'] == vm_id_test].copy()

# Conversion du timestamp pour un affichage lisible
vm_data['Time_Step'] = range(len(vm_data)) 

plt.figure(figsize=(15, 6))
plt.plot(vm_data['Time_Step'][:200], vm_data['Power_Usage_Watts'][:200], color='green', label='Consommation (Watts)')
plt.fill_between(vm_data['Time_Step'][:200], vm_data['Power_Usage_Watts'][:200], alpha=0.3, color='green')
plt.title(f"Profil de Consommation Énergétique - VM: {vm_id_test} (200 premiers relevés)")
plt.xlabel("Temps (Relevés toutes les 5 mins)")
plt.ylabel("Puissance (Watts)")
plt.grid(True, linestyle='--')
plt.legend()
plt.savefig(os.path.join(path_projet, 'profil_energie_vm.png'))
print("Graphique 2 : Profil énergétique de la VM sauvegardé.")

print("-" * 30)
print("Analyse terminée ! Regardez les images PNG dans votre dossier.")