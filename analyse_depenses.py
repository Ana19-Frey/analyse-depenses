import pandas as pd
import matplotlib.pyplot as plt

# Données 

depenses = {
    "Categorie": ["Loyer", "Nourriture", "Transport", "Loisirs", "Santé", "Autres"],
    "Montant": [70000, 150000, 40000, 40000, 7000, 30000]
}

df = pd.DataFrame(depenses)

#  Calcul

depense_totale = df["Montant"].sum()
depense_moyenne = df["Montant"].mean()
categorie_max = df.loc[df["Montant"].idxmax(), "Categorie"]

print(" Résultats de l'analyse :")
print(df)
print(f"\nDépense totale : {depense_totale} FCFA")
print(f"Dépense moyenne : {round(depense_moyenne, 2)} FCFA")
print(f"Catégorie la plus coûteuse : {categorie_max}")


# Visualisation

plt.pie(
    df["Montant"], 
    labels=df["Categorie"], 
    autopct="%2.2f%%", 
    colors=["#ff9999","#66b3ff","#99ff99","#ffcc99","#c2c2f0","#ffb3e6"]
)
plt.title("Répartition des dépenses personnelles")
plt.savefig("repartition_depenses.png")
plt.show()
