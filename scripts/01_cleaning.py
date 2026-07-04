import pandas as pd

# 1. Charger le dataset
df = pd.read_csv('data/Superstore.csv', encoding='latin1')

# 2. Afficher les infos de base
print("=== DIMENSIONS ===")
print(f"Lignes: {len(df)}, Colonnes: {len(df.columns)}")

print("\n=== TYPES AVANT NETTOYAGE ===")
print(df.dtypes)

# 3. Convertir les dates
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# 4. Renommer les colonnes (supprimer les espaces)
df.columns = df.columns.str.replace(' ', '_').str.replace('-', '_')

# 5. Vérifier le résultat
print("\n=== TYPES APRÈS NETTOYAGE ===")
print(df.dtypes)

print("\n=== APERÇU DES DONNÉES ===")
print(df.head(3))

# 6. Sauvegarder le fichier nettoyé
df.to_csv('data/Superstore_Clean.csv', index=False, sep=';', decimal=',')
print("\n✅ Fichier nettoyé sauvegardé : Superstore_Clean.csv")