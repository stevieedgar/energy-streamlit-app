import pandas as pd
import glob
import os

# --- CONFIGURATION DES CHEMINS ---
path_source = r'C:\Users\Stevie\Downloads\archive\fastStorage\2013-8'
path_projet = r'C:\Users\Stevie\Projet data'

all_files = glob.glob(os.path.join(path_source, "*.csv"))
print(f"Nombre de fichiers trouvés : {len(all_files)}")

li = []

# On traite les 100 premiers fichiers pour commencer
for filename in all_files[:100]:
    try:
        # Lecture avec le séparateur point-virgule + tabulation
        df = pd.read_csv(filename, sep=';\t', engine='python')
        
        # Nettoyage intelligent des noms de colonnes pour éviter les doublons
        new_cols = []
        for c in df.columns:
            c = c.strip()
            if '[%]' in c:
                c = c.replace('[%]', '').strip() + '_pct'
            elif '[MHZ]' in c:
                c = c.replace('[MHZ]', '').strip() + '_mhz'
            elif '[KB]' in c:
                c = c.replace('[KB]', '').strip() + '_kb'
            elif '[KB/s]' in c:
                c = c.replace('[KB/s]', '').strip() + '_kbs'
            else:
                c = c.replace('[ms]', '').strip()
            # On remplace les espaces par des underscores
            new_cols.append(c.replace(' ', '_'))
        
        df.columns = new_cols
        
        # Ajout de l'identifiant de la VM
        df['VM_ID'] = os.path.basename(filename)
        
        # CALCUL DE LA CIBLE (Power_Usage_Watts)
        # On utilise explicitement la colonne en POURCENTAGE (_pct)
        if 'CPU_usage_pct' in df.columns:
            # Modèle : 100W (repos) + 150W (charge max) * % d'utilisation
            df['Power_Usage_Watts'] = 100 + (150 * (df['CPU_usage_pct'] / 100))
            li.append(df)
            
    except Exception as e:
        print(f"Erreur sur le fichier {filename}: {e}")

# Vérification avant fusion
if li:
    full_df = pd.concat(li, axis=0, ignore_index=True)
    output_path = os.path.join(path_projet, 'donnees_propres.csv')
    full_df.to_csv(output_path, index=False)
    print("-" * 30)
    print(f"SUCCÈS ! Fichier généré : {output_path}")
    print(f"Nombre de lignes cumulées : {len(full_df)}")
    print(f"Colonnes disponibles : {list(full_df.columns)}")
else:
    print("ERREUR : Aucun fichier n'a pu être traité. Vérifiez le chemin source.")