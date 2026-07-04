import pandas as pd
import mysql.connector

# 1. Charger le dataset nettoyé
df = pd.read_csv('../data/Superstore_Clean.csv')

# 2. Connecter à MySQL
conn = mysql.connector.connect(
    host='localhost',
    port=3306,
    user='root',
    password='',
    database='superstore'
)

cursor = conn.cursor()

# 3. Créer la table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        Row_ID INT,
        Order_ID VARCHAR(20),
        Order_Date DATE,
        Ship_Date DATE,
        Ship_Mode VARCHAR(50),
        Customer_ID VARCHAR(20),
        Customer_Name VARCHAR(100),
        Segment VARCHAR(50),
        Country VARCHAR(50),
        City VARCHAR(50),
        State VARCHAR(50),
        Postal_Code VARCHAR(20),
        Region VARCHAR(20),
        Product_ID VARCHAR(20),
        Category VARCHAR(50),
        Sub_Category VARCHAR(50),
        Product_Name VARCHAR(255),
        Sales FLOAT,
        Quantity INT,
        Discount FLOAT,
        Profit FLOAT
    )
""")

# 4. Insérer les données
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO orders VALUES 
        (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, tuple(row))

conn.commit()
cursor.close()
conn.close()

print(f"✅ {len(df)} lignes importées dans MySQL")