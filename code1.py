import pandas as pd
import numpy as np
import  matplotlib.pyplot as plt
print("-----------ANALYSE D'UN TABLEAU DE VENTE-----------")
table_vente = pd.read_csv(r"cas_pratique_python_ventes.csv")
print(table_vente.head(),"\n",table_vente.info(),"\n",table_vente.describe(),"\n",table_vente.shape,"\n")

# clacul du CA de chaque vente
table_vente["CA_vente"] = table_vente["Quantite"]*table_vente["Prix"]
print("clacul du CA de chaque vente\n",table_vente,"\n")

# produit le plus rentable
best_product= table_vente.groupby("Produit").agg( CA_produit=("CA_vente","sum"), Quantite_totale=("Quantite","sum"))
print("produit le plus rentable\n",best_product,"\n")
#meilleur vendeur
best_seller= table_vente.groupby("Vendeur").agg( CA_produit=("CA_vente","sum"), Quantite_totale=("Quantite","sum"))
print("meilleur vendeur\n",best_seller.sort_values(["CA_produit","Quantite_totale"], ascending=[False,False]),"\n")

#table croisé
cross_table= table_vente.pivot_table(values= "CA_vente", index="Produit",columns="Ville", aggfunc="mean", fill_value=0)
print("table croisé\n",cross_table)
# CA_VENTE>1000
CA_sup= table_vente[table_vente["CA_vente"]>1000] 
CA_sup= CA_sup.sort_values("CA_vente",ascending=False)
print("CA_VENTE>1000\n",CA_sup,"\n")
# ventes de Douala
CA_dla= table_vente[table_vente["Ville"]== "Douala"] 
CA_dla= CA_dla.sort_values("CA_vente",ascending=False)
print(" ventes de Douala\n",CA_dla,"\n")
#valeurs abérantes
IQR= table_vente["CA_vente"].quantile(0.75)-table_vente["CA_vente"].quantile(0.25)
borne_inf = table_vente["CA_vente"].quantile(0.25)-(1.5*IQR)
borne_sup= table_vente["CA_vente"].quantile(0.75)+(1.5*IQR)
Ab_value= table_vente[(table_vente["CA_vente"]< borne_inf) | (table_vente["CA_vente"]> borne_sup)]  
print("valeurs abérantes\n",Ab_value,"\n")
#histogramme des CA
print("-----voir les graphes pour une meilleure comprehension------")
plt.figure(figsize=(6,4))
lab_hist= table_vente.loc[:,["Quantite","CA_vente"]] #fautes!!!!
plt.hist(lab_hist, bins= 10)
plt.xticks(np.arange(0,2500,200))
plt.grid(True)
plt.title(" histogramme du chiffre d'affaire des ventes")
plt.xlabel("chiffre d'affaire")
plt.ylabel("nombre de commandes")

#diagramme du CA
plt.figure(figsize=(6,4))
CA_product= table_vente.groupby("Produit")["CA_vente"].sum()
CA_product.plot(kind="bar",title="chiffre d'affiare par produit")
plt.grid(True)
plt.xlabel("produits")
plt.ylabel("Chiffre d'affaire")

#diagramme circulaire
plt.figure(figsize=(6,4))
prix_villes = table_vente.groupby("Ville")["Prix"].sum() #fautes!!!
plt.pie(prix_villes, labels= prix_villes.index, autopct="%1.1f%%",startangle=90)
plt.axis("equal")
plt.title("repartition des ventes par villes")

#affichage des graphes
plt.tight_layout()
plt.show()

print("------rapport apres analyse des données des ventes--------------\n")

print("cout moyen des  différentes ventes effectuées: 375F \n cout le plus bas sur les différentes ventes effectuées: 200F\n cout le plus élevé sur les différentes ventes effectuées: 500F\n article le plus vendu parmi ces ventes est << le PC >> avec un chiffre d'affaire qui s'élève à environ 4500F sur 9 ventes effectuées.\n L'employé le plus actif sur ces ventes est << JEAN >> avec un chiffre d'affaire de 3700F. Et il a à son actif 9 ventes effectuées.\n La ville avec le CA le plus élevé est << YAOUNDE >> avec comme article principal le << le PC >>\n La ville avec des ventes les plus réccurents est << DOUALA >> avec 53.3% des ventes.\n la ville la moins active dans les ventes est <<BAFOUSSAM >> avec seulement 13.3% des ventes.\n On classe donc comme suit:\n PC ----> YAOUNDE\n TABLETTE ----> BAFOUSSAM\n TELEPHONE ----> DOUALA\n Remarques:\n les clients sollicitent plus des articles aves des prix compris dans un intervalle de [1; 200]F\n CA des telephones ~~ CA tablettes.Donc malgré la rareté des commandes des tablettes sont prix réhauuser équilibre ses revenus" )
