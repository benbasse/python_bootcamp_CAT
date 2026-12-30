import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


df = pd.read_json("football.json")

print(df.head())

print(df.info())

print(df.describe())

#affichage des 10 premieres lignes de la dataframe
print(df.head(10))

# affichage des dimensions de la dataframe
print(f"Nombre de lignes: {df.shape[0]}, Nombre de colonnes: {df.shape[1]}")

# affichage les noms des colonnes de la dataframe
print(df.columns)

# affichages des types de donnees de chaque colonne
print(df.dtypes)

# affichage des statistiques descriptives de la dataframe
print(df.describe())

# affichages des listes des champisionnat disponibles dans la dataframe
print(df["division"].unique())

# compter le nombre de championnat disponible dans la dataframe
print(df["division"].value_counts())

# determinons la premiere et la derniere date du dataset
print(f"Première date: {df['date'].min()}")
print(f"Dernière date: {df['date'].max()}")

## Partie B
# Nettoyage des donnees
# compter les valeurs manquantes de chaque colonne
print(df.isna().sum())

# verifier les doublons
print(f"Nombre de doublons: {df.duplicated().sum()}")

# supprimer des lignes dont les scores sont manquants
df.dropna(subset=["home_score", "away_score"], inplace=True)
print(df.isna().sum()) #verification apres suppression des lignes avec des valeurs manquantes

# conversion de la colonne "date" en format datetime
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d")
print(df.dtypes) #verification apres conversion de la colonne "date" en format datetime

# extraire l'annee de chaque match dans une colonne annee
df["year"] = df["date"].dt.year
print(df["year"].unique()) # afficher les années uniques

# extraire le mois de chaque match dans une colonne mois
df["month"] = df["date"].dt.month
print(df["month"].unique()) # afficher les mois uniques

# verifier que les scores sont des nombres entiers
df["home_score"] = pd.to_numeric(df["home_score"], errors='raise')
df["away_score"] = pd.to_numeric(df["away_score"], errors='raise')
print(df.dtypes) #verification apres conversion des colonnes "home_score" et "away_score" en format entier
print(df.head(10)) # afficher les 10 premieres lignes de la dataframe apres nettoyage des donnees

# convertir en entier les scores
df["home_score"] = df["home_score"].astype(int)
df["away_score"] = df["away_score"].astype(int)

# reinstaller les indexs apres nettoyage des donnees
df.reset_index(drop=True, inplace=True)

# changement de index de la dataframe pour mettre la colonne "date" comme index
df.set_index("date", inplace=True)
print(df.head(10)) # afficher les 10 premieres lignes de la dataframe apres changement de index 

### Pourquoi ne faut-il pas remplacer un score manquant par 0 ?
# Remplacer un score manquant par 0 peut introduire des biais dans l'analyse des données et fausser les résultats.
# Un score manquant peut signifier que le match n'a pas été joué,
#  annulé ou que les données n'ont pas été enregistrées correctement.
#  En remplaçant ces valeurs par 0, on pourrait interpréter à tort que
#  l'équipe a perdu ou que le match s'est terminé par un score nul, 
# ce qui ne reflète pas la réalité des événements. Il est préférable 
# de traiter les valeurs manquantes de manière appropriée, soit en
#  les excluant de l'analyse.

## Partie C
# Selection et Filtrage des donnees
# afficher tous les matchs de premiere league anglaise
premier_league = df[df["division"] == "English Premier League"]
print(premier_league.head(10)) # afficher les 10 premieres lignes de la dataframe premier_league
premier_league_another_way = df.query('division == "English Premier League"')
print(premier_league_another_way.head(10)) # afficher les 10 premieres

# afficher les matchs de barcelone a domicile (home team)
barcelona_home = df[df["home_team"] == "Barcelona"]
print(barcelona_home.head(10)) # afficher les 10 premieres lignes de la dataframe bar

# afficher les matches dont le score total est superieur ou egal a 6
high_scoring_matches = df[(df["home_score"] + df["away_score"]) >= 6]
print(high_scoring_matches.head(10)) # afficher les 10 premieres lignes de la dataframe

# afficher les matchs dont le score est terminé par un nul (draw)
draw_matches = df[df["home_score"] == df["away_score"]]
print(draw_matches.head(10)) # afficher les 10 premieres lignes de la dataframe draw_matches

# afficher les matchs durant lesquels l'equipe a domicile a gagner
home_wins = df[df["home_score"] > df["away_score"]]
print(home_wins.head(10)) # afficher les 10 premieres lignes de la dataframe home

# afficher les matchs durant lesquels l'equipe a exterieur a gagner
away_wins = df[df["away_score"] > df["home_score"]]
print(away_wins.head(10)) # afficher les 10 premieres lignes de la dataframe away_wins

# afficher les matchs jouer en 2016
matches_2016 = df[df["year"] == 2016]
print(matches_2016.head(10)) # afficher les 10 premieres lignes de la dataframe

# afficher les matches du Real Madrid ou Bacelona, a domicile ou a l'exterieur
# affichons tous les noms des equipes de la dataframe
print(df["home_team"].unique())
real_madrid_and_barcelona = df[(df["home_team"].isin(["R. Madrid", "Barcelona"])) | (df["away_team"].isin(["R. Madrid", "Barcelona"]))]
print(real_madrid_and_barcelona.head(10)) # afficher les 10 premieres lignes de la dataframe

## partie D
# Creation de nouvelles variables
## Nombre de buts
# Creer une colonne "total_goals" qui correpondant a la somme des scores des deux equipes 
df["total_goals"] = df["home_score"] + df["away_score"]
print(df.head(10)) # afficher les 10 premieres lignes de la dataframe apres creation de la colonne total_goals

## Resultat
# Creer une colonne resultat contenant
# - Une victoire domicile
# - Une victoire exterieur
# - Un match nul
df["result"] = np.select([
    df["home_score"] > df["away_score"], 
    df["home_score"] < df["away_score"]], 
    ["Home Win", "Away Win"],
    default="Draw"
)
print(df.head(10)) # afficher les 10 premieres lignes de la dataframe apres

df["result"] = np.where(
    df["home_score"] > df["away_score"], "Home Win",
    np.where(
        df["home_score"] < df["away_score"], "Away Win",
        "Draw"
    )
)

print(df.head(10))

# Ecart de buts
# Creer une colonne "ecart_buts" representant la difference absolue entre les deux scores
df["ecart_buts"] = df["home_score"] - df["away_score"]
print(df.head(10)) # afficher les 10 premieres lignes de la dataframe apres creation de la colonne ecart_buts

# Categorie de match
## Creer une colonne "categorie_match" 
# - match ferme: moins de 2 buts
# - match equilibre : entre 2 et 4 buts
# - match spectaculaire : au moins 5 buts
df["categorie_match"] = np.select([
    df["total_goals"] < 2, 
    df["total_goals"].between(2, 4), 
    df["total_goals"] >= 5], 
    ["Match fermé", "Match équilibré", "Match spectaculaire"]
)
print(df.head(10)) # afficher les 10 premieres lignes de la dataframe apres creation de la colonne categorie_match

# Partie E
#  Analyse statistique
# 1 Calculer le nombre de buts inscrit
total_goals_scored = df["total_goals"].sum()

# 2 calculer le moyenne de buts par match
average_goals_per_match = df["total_goals"].mean()

# 3 calculer le nombre de but moyen inscrit a domicile 
average_home_goals = df["home_score"].mean()

# 4 calculer le nombre de but moyen inscrit a l'exterieur
average_away_goals = df["away_score"].mean()

# 5 Determiner le match ayant enregistre le plus grand nombre de buts
highest_scoring_match = df[df["total_goals"] == df["total_goals"].max()]

# 6 Calculer le nombre de match par championnat
matches_per_division = df["division"].value_counts()

# 7 Calculer le moyen de buts par championnat
average_goals_per_division = df.groupby("division")["total_goals"].mean()

# 8 Calculer le nombre de victoire domicile, victoire exterieur et match nul
home_wins = df[df["result"] == "Home Win"].shape[0]
away_wins = df[df["result"] == "Away Win"].shape[0]
draws = df[df["result"] == "Draw"].shape[0]

# 9 calculer le pourcentage de chaque resultat (victoire domicile, victoire exterieur et match nul)
total_matches = df.shape[0]
home_win_percentage = (home_wins / total_matches) * 100
away_win_percentage = (away_wins / total_matches) * 100
draw_percentage = (draws / total_matches) * 100

# 10 Afficher les 10 equipes ayant inscript le plus de buts a domicile
top_10_team = df[df["home_score"] > df["away_score"]]
print(top_10_team.head(10))

# Partie F
## Visualisation avec Matplotlib
# Exercice 1 repartition des matchs par championnat
# Creer une graphique circulaire representant les victoires a domicile, les victoires a l'exterieur, et les matches nuls
plt.figure(figsize=(6,6))
plt.pie(
    [home_wins, away_wins, draws],
    labels=["Victoire domicile", "Victoire exterieur", "Match nul"],
    autopct="%1.1f%%", #signification: 
    colors=["#4CAF50", "#2196F3", "#FFC107"],
    startangle=90
)
plt.title("Repartition des resultats des matchs")
plt.show()

# creer un graphique en barre representant la moyenne de buts par championnat
# reset_index() transforme la Series average_goals_per_division (index=division) en DataFrame a 2 colonnes
average_goals_per_division_df = average_goals_per_division.reset_index()
average_goals_per_division_df.columns = ["Catégorie", "Valeur"] # on renomme les colonnes pour le graphique

plt.figure(figsize=(10, 6)) # cree une nouvelle figure (largeur=10, hauteur=6 pouces)
sns.barplot( # graphique en barres : une barre par championnat
    data=average_goals_per_division_df,
    x="Catégorie", y="Valeur", palette="pastel"
)
plt.title("la moyenne de buts par championnat") # titre du graphique
plt.xticks(rotation=90) # rotation des noms de championnat pour eviter le chevauchement
plt.tight_layout() # ajuste les marges pour que les labels ne soient pas coupes
plt.show() # ouvre la fenetre affichant le graphique


# calculer le nombre total de but par annee et representer cette evolution avec plt.plot
# groupby("year") regroupe les matchs par annee, sum() additionne les buts de chaque groupe
goals_per_year = df.groupby("year")["total_goals"].sum()

plt.figure(figsize=(10, 6)) # nouvelle figure
plt.plot(goals_per_year.index, goals_per_year.values, marker="o") # ligne reliant chaque annee (x) a son total de buts (y), un point rond par annee
plt.title("Evolution du nombre total de buts par annee") # titre du graphique
plt.xlabel("Annee") # legende de l'axe horizontal
plt.ylabel("Nombre total de buts") # legende de l'axe vertical
plt.tight_layout() # evite que les labels soient coupes sur les bords
plt.show() # affiche la figure

# Creer un histogramme du nombre total de but par match
plt.figure(figsize=(10, 6)) # nouvelle figure
# hist() compte le nombre de matchs pour chaque valeur de total_goals
# bins = un intervalle par valeur entiere (0,1,2,...,max+1) pour ne pas regrouper plusieurs scores ensemble
plt.hist(df["total_goals"], bins=range(0, df["total_goals"].max() + 2), edgecolor="black")
plt.title("Distribution du nombre de buts par match") # titre du graphique
plt.xlabel("Nombre de buts") # legende de l'axe horizontal
plt.ylabel("Nombre de matchs") # legende de l'axe vertical
plt.tight_layout() # evite que les labels soient coupes sur les bords
plt.show() # affiche la figure

# relation entre les buts a domicile et a l'exterieur Creer une nuage de points
plt.figure(figsize=(8, 8)) # nouvelle figure carree
plt.scatter(df["home_score"], df["away_score"], alpha=0.3) # un point par match (x=buts domicile, y=buts exterieur), alpha=0.3 rend les points semi-transparents pour voir les superpositions
plt.title("Relation entre les buts a domicile et a l'exterieur") # titre du graphique
plt.xlabel("Buts a domicile") # legende de l'axe horizontal
plt.ylabel("Buts a l'exterieur") # legende de l'axe vertical
plt.tight_layout() # evite que les labels soient coupes sur les bords
plt.show() # affiche la figure

### Construire un classement complet
# Vous devrait construire un classement general pour un championnat et une saison de leur choix
# regle du classement
# - Victoire 3 points
#  - Match nul 1 point
# - Defait 0 point
# le classement devra contenir : Colonne significatif
# - Equipe  Nom de l'equipe,
# MJ matchs joue
# V victoires
# D defaites
# N null

# Classement de l'English Premier League pour la saison 2016
championnat_choisi = "English Premier League" # championnat choisi
saison_choisie = 2016 # annee choisie

# filtrage : on ne garde que les matchs du championnat et de l'annee choisis
saison_df = df[(df["division"] == championnat_choisi) & (df["year"] == saison_choisie)]

# values.ravel() aplatit les 2 colonnes home_team/away_team en une seule liste, pd.unique() enleve les doublons
equipes = pd.unique(saison_df[["home_team", "away_team"]].values.ravel())

# creation du tableau de classement avec toutes les colonnes initialisees a 0
classement = pd.DataFrame({"Equipe": equipes})
classement["MJ"] = 0   # matchs joues
classement["V"] = 0    # victoires
classement["N"] = 0    # matchs nuls
classement["D"] = 0    # defaites
classement["BP"] = 0   # buts pour (marques)
classement["BC"] = 0   # buts contre (encaisses)
classement["Points"] = 0
classement.set_index("Equipe", inplace=True) # l'index devient le nom de l'equipe, pour utiliser classement.loc[equipe, colonne]

# iterrows() parcourt chaque match (ligne) un par un pour mettre a jour les stats des 2 equipes
for _, match in saison_df.iterrows():
    home, away = match["home_team"], match["away_team"]
    home_score, away_score = match["home_score"], match["away_score"]

    classement.loc[home, "MJ"] += 1 # un match joue en plus pour l'equipe a domicile
    classement.loc[away, "MJ"] += 1 # un match joue en plus pour l'equipe a l'exterieur
    classement.loc[home, "BP"] += home_score # buts marques par l'equipe a domicile
    classement.loc[home, "BC"] += away_score # buts encaisses par l'equipe a domicile
    classement.loc[away, "BP"] += away_score # buts marques par l'equipe a l'exterieur
    classement.loc[away, "BC"] += home_score # buts encaisses par l'equipe a l'exterieur

    # attribution des points et du resultat (victoire/nul/defaite) selon le score final
    if home_score > away_score:
        classement.loc[home, "V"] += 1
        classement.loc[home, "Points"] += 3
        classement.loc[away, "D"] += 1
    elif away_score > home_score:
        classement.loc[away, "V"] += 1
        classement.loc[away, "Points"] += 3
        classement.loc[home, "D"] += 1
    else:
        classement.loc[home, "N"] += 1
        classement.loc[away, "N"] += 1
        classement.loc[home, "Points"] += 1
        classement.loc[away, "Points"] += 1

classement["Diff"] = classement["BP"] - classement["BC"] # difference de buts, critere de departage
classement.sort_values(by=["Points", "Diff"], ascending=False, inplace=True) # tri par points puis par difference de buts, du plus grand au plus petit

print(classement) # affiche le classement final

