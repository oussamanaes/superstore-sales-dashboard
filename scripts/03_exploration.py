import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Charger le dataset nettoyé
df = pd.read_csv('../data/Superstore_Clean.csv')

# 2. Convertir les dates
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Ship_Date'] = pd.to_datetime(df['Ship_Date'])

# 3. Infos générales
print("=== DIMENSIONS ===")
print(f"Lignes: {len(df)}, Colonnes: {len(df.columns)}")

print("\n=== STATISTIQUES GÉNÉRALES ===")
print(df[['Sales', 'Profit', 'Quantity', 'Discount']].describe().round(2))

# 4. Ventes par catégorie
plt.figure(figsize=(8, 5))
df.groupby('Category')['Sales'].sum().sort_values().plot(kind='barh', color='steelblue')
plt.title('Chiffre d\'affaires par catégorie')
plt.xlabel('Ventes ($)')
plt.tight_layout()
plt.savefig('../data/01_ventes_categorie.png')
plt.show()
print("✅ Graphique 1 sauvegardé")

# 5. Profit par région
plt.figure(figsize=(8, 5))
df.groupby('Region')['Profit'].sum().sort_values().plot(kind='barh', color='seagreen')
plt.title('Profit par région')
plt.xlabel('Profit ($)')
plt.tight_layout()
plt.savefig('../data/02_profit_region.png')
plt.show()
print("✅ Graphique 2 sauvegardé")

# 6. Evolution des ventes mensuelles
df['Mois'] = df['Order_Date'].dt.to_period('M')
ventes_mensuelles = df.groupby('Mois')['Sales'].sum()
plt.figure(figsize=(14, 5))
ventes_mensuelles.plot(kind='line', color='steelblue', linewidth=2)
plt.title('Evolution des ventes mensuelles (2014-2017)')
plt.xlabel('Mois')
plt.ylabel('Ventes ($)')
plt.tight_layout()
plt.savefig('../data/03_evolution_ventes.png')
plt.show()
print("✅ Graphique 3 sauvegardé")

# 7. Relation Discount / Profit
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='Discount', y='Profit', alpha=0.4, color='tomato')
plt.title('Impact des remises sur le profit')
plt.xlabel('Remise')
plt.ylabel('Profit ($)')
plt.tight_layout()
plt.savefig('../data/04_discount_profit.png')
plt.show()
print("✅ Graphique 4 sauvegardé")