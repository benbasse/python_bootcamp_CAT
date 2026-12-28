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
