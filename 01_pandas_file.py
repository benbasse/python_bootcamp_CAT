# importation de pandas 
import pandas as pd


# s1 = pd.Series([
#     12, 13, 14, 15, 16, 17, 18, 19
# ])
# print(s1)

# dataframes
df = {
    "nom": ["mamadou", "alioune", "fatou", "coumba"],
    "age": [18, 20, 32, 28],
    "note": [17, 20, 11, 8]
}

# creation de la dataframe
df = pd.DataFrame(df)

print(df)

# la decription
# print(df.describe())

