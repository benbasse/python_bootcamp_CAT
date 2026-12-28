import pandas as pd

# importation de la dataset
df = pd.read_csv("titanic.csv")

# print(df.info()) 

# print(df.head())

# print(df.describe())

# verification des valeurs manquantes
# print(df.isna().sum())

# conversion de la colonne "Sex" en valeurs numeriques
# convertir tout en minuscules avant de faire le mapping
df["Sex"] = df["Sex"].str.lower()
df["Sex"] = df["Sex"].map({"male": 0, "female": 1})

# conversion age en valeurs numeriques
df["Age"] = pd.to_numeric(df["Age"], errors='raise')

# pour la suppresion des NA et la modification de la dataframe
df.dropna(inplace = True)

#l'index normal et on met l'index de la colonne "PassengerId"
df.set_index("PassengerId", inplace = True)

# print(df.head())

# maintenant on va sauvegarder la dataframe modifiée dans un nouveau fichier CSV
df.to_csv("titanic_cleaned.csv", index = True)
print("Dataframe modifiée sauvegardée dans le fichier titanic_cleaned.csv")
print(df.head())


#--------------------------------------TD---------------------------------------- 
# afficher les 10 premières lignes de la dataframe
print(df.head(10))

# afficher le nombre de lignes et de colonnes de la dataframe
print(f"Nombre de lignes: {df.shape[0]}, Nombre de colonnes: {df.shape[1]}")

# afficher les informations generale du dataframe
print(df.info())

# afficher  les statistiques descriptives du dataframe
print(df.describe())

# afficher uniquement les colonnes "Sex", "Age", "Name", 
print(df[["Sex", "Age", "Name"]].head(10))

# afficher les 10 premieres lignes et les 5 derniers colonnes de la dataframe
print(df.iloc[:10, -5:])

# afficher les passagers situes entre les lignes 10 et 20 , 30 et 40
print(df.iloc[10:20, :])

# afficher uniquement les colonnes survived, Pclass, Far
print(df[["Survived", "Pclass", "Fare"]].head(10))

# afficher les passagers qui ont moins de 18 ans 
print(df[df["Age"] < 18])

# afficher les passagers ayant survecu
print(df[df["Survived"] == 1])

# ---------------------------------------------------------------------------------------------
# le nombre de personnes totales dans le bateau
total_people = len(df)
print(f"Nombre total de personnes dans le bateau: {total_people}")

# on sorte maintenant les femmes et les hommes dans deux variables differentes
females = df[df["Sex"] == 1]
men = df[df["Sex"] == 0]

print(f"Nombre de femmes: {len(females)}")
print(f"Nombre d'hommes: {len(men)}")

# on sort le nombre de femmes vivantes et le nombre d'hommes vivants
females_alive = females[females["Survived"] == 1]
men_alive = men[men["Survived"] == 1]

print(f"Nombre de femmes vivantes: {len(females_alive)}")
print(f"Nombre d'hommes vivants: {len(men_alive)}")

# on sort le nombre de femmes mortes et le nombre d'hommes morts
females_dead = females[females["Survived"] == 0]
men_dead = men[men["Survived"] == 0]

print(f"Nombre de femmes mortes: {len(females_dead)}")
print(f"Nombre d'hommes morts: {len(men_dead)}")

# SibSp  Parch    Ticket     Fare Cabin Embarked
# le nombre de personnnes qui etaient avec des frères et soeurs ou des conjoints
sibsp = df[df["SibSp"] > 0]
print(f"Nombre de personnes avec des frères et soeurs ou des conjoints: {len(sibsp)}")

# le nombre de personnes qui etaient avec des parents ou des enfants
parch = df[df["Parch"] > 0]
print(f"Nombre de personnes avec des parents ou des enfants: {len(parch)}")

# On sorte le nombre d'hommes de premier classe qui ont payé plus de 100 dollars pour le billet
men_expensive_ticket = men[(men["Fare"] > 100) & (men["Pclass"] == 1)]
print(f"Nombre d'hommes de premier classe ayant payé plus de 100 dollars pour le billet: {len(men_expensive_ticket)}")


# afficher les hommes de troisieme classe qui n'ont pas survécu 
men_third_class_dead = df[(df["Pclass"] == 3) & (df["Survived"] == 0)]
print(f"Nombre d'hommes de troisième classe qui n'ont pas survécu: {len(men_third_class_dead)}")

# le nombre d'hommes mortent au total 
men_dead_total = len(men_dead)
print(f"Nombre total d'hommes morts: {men_dead_total}") 

# changer les entetes de colonnes pour plus de clarté
# df.rename(columns = {
#     "Pclass": "Classe",
#     "Sex": "Sexe",
#     "Age": "Âge",
#     "SibSp": "Frères_Soeurs_Conjoints",
#     "Parch": "Parents_Enfants",
#     "Fare": "Tarif",
#     "Embarked": "Port_Embarquement"
# }, inplace = True)
