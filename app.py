import plotly.express as px
import pandas as pd

données = pd.read_csv("https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv")
# données: variable que stocke le tableau
# pd.read_csv: fonction qui va chercher le fichier CSV et le transforme en tableau structuré


# VENTES PAR REGION

figure = px.pie(données, values="qte", names="region", title="quantité vendue par région")
# px.pie(): demande a Plotly de créer un diagramme circulaire
# données: indique au graphique d'utiliser le tableau de data
# values: désigne la colonne numérique qui servira à calculer la taille des parts du diagramme
# names: désigne la colonne de texte qui servira à nommer chaque part (étiquette)
# title: définit le titre qui s'affiche en haut du diagramme

figure.write_html("ventes-par-region.html")
# fonction qui transforme le graphique en fichier html

print("ventes-par-région.html généré avec succès !")
# message de succes dans la console



# VENTE PAR PRODUIT

figure2 = px.pie(données, values="qte", names="produit", title="quantité vendue par produit" )

figure2.write_html("ventes-par-produit.html")

print("vente-par-produit.html généré avec succes !")

# CHIFFRE D'AFFAIRE PAR PRODUIT

figure3 = px.pie(données, values="prix", names="produit", title="chiffre d'affaire par produit" )

figure3.write_html("chiffre-d'affaire-par-produit.html")

print("chiffre-d'affaire-par-produit.hmtl généré avec succes !")

