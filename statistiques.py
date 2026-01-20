import pandas as pd
import matplotlib.pyplot as plt

# ===============================
# PARKINGS VOITURE
# ===============================

# 1️⃣ Lecture du fichier
df_voiture = pd.read_csv(
    "parkings_voiture.csv",
    sep=",",
    names=["datetime", "parking", "available", "total"]
)

# 2️⃣ Conversion datetime
df_voiture["datetime"] = pd.to_datetime(df_voiture["datetime"], errors="coerce")

# 3️⃣ Nettoyage
df_voiture = df_voiture.dropna(subset=["datetime", "available", "total"])

# 4️⃣ Calcul du taux d’occupation PAR LIGNE
df_voiture["taux_occupation"] = (
    (df_voiture["total"] - df_voiture["available"])
    / df_voiture["total"] * 100
).round(2)

# ➜ Sauvegarde taux par ligne
df_voiture.to_csv(
    "voiture_taux_par_ligne.csv",
    index=False
)

print("✅ voiture_taux_par_ligne.csv créé")
print(df_voiture.head(10))

# 5️⃣ Extraction jour et heure
df_voiture["jour"] = df_voiture["datetime"].dt.date
df_voiture["heure"] = df_voiture["datetime"].dt.hour

# 6️⃣ Moyenne par parking et par heure
moyenne_par_heure_parking = (
    df_voiture
    .groupby(["parking", "heure"])["taux_occupation"]
    .mean()
    .unstack(fill_value=0)
)

# ➜ Sauvegarde
moyenne_par_heure_parking.to_csv(
    "voiture_moyenne_parking_par_heure.csv"
)

print("\n🏎️ Moyenne par parking et par heure :")
print(moyenne_par_heure_parking)

# 7️⃣ Moyenne globale par heure
moyenne_globale_heure = (
    df_voiture
    .groupby("heure")["taux_occupation"]
    .mean()
)

# ➜ Sauvegarde
moyenne_globale_heure.to_csv(
    "voiture_moyenne_globale_par_heure.csv",
    header=["taux_occupation_moyen"]
)

print("\n🏎️ Taux moyen global par heure :")
print(moyenne_globale_heure)

# 8️⃣ Heure la plus saturée
heure_pic = moyenne_globale_heure.idxmax()
taux_pic = moyenne_globale_heure.max()

df_heure_pic = pd.DataFrame({
    "heure": [heure_pic],
    "taux_occupation": [round(taux_pic, 2)]
})

df_heure_pic.to_csv(
    "voiture_heure_pic.csv",
    index=False
)

print(f"\n🚨 Heure la plus saturée : {heure_pic}h avec {taux_pic:.2f}%")


# 9️⃣ Graphique
plt.figure(figsize=(10, 5))
plt.plot(
    moyenne_globale_heure.index,
    moyenne_globale_heure.values,
    marker="o"
)
plt.title("Évolution horaire du taux moyen d’occupation des parkings voiture")
plt.xlabel("Heure")
plt.ylabel("Taux d’occupation (%)")
plt.xticks(range(0, 24))
plt.grid(True)
plt.show()





# ===============================
# PARKINGS VÉLO
# ===============================

df_velo = pd.read_csv(
    "parkings_velo.csv",
    sep=",",
    names=["datetime", "station", "available", "total"]
)

df_velo["datetime"] = pd.to_datetime(df_velo["datetime"], errors="coerce")

df_velo = df_velo.dropna(subset=["datetime", "available", "total"])

df_velo["jour"] = df_velo["datetime"].dt.date
df_velo["heure"] = df_velo["datetime"].dt.hour

# Taux de disponibilité des vélos
df_velo["taux_disponibilite"] = (
    df_velo["available"] / df_velo["total"] * 100
).round(2)

# ➜ Sauvegarde par ligne
df_velo.to_csv(
    "velo_taux_par_ligne.csv",
    index=False
)

print("\n✅ velo_taux_par_ligne.csv créé")
print(df_velo.head(10))

# Moyenne par station
moyenne_velo_station = (
    df_velo
    .groupby("station")["taux_disponibilite"]
    .mean()
    .sort_values(ascending=False)
)

moyenne_velo_station.to_csv(
    "velo_moyenne_par_station.csv",
    header=["taux_disponibilite_moyen"]
)

print("\n🚲 Moyenne par station vélo :")
print(moyenne_velo_station)

# Moyenne globale par heure
moyenne_velo_par_heure = (
    df_velo
    .groupby("heure")["taux_disponibilite"]
    .mean()
)

moyenne_velo_par_heure.to_csv(
    "velo_moyenne_globale_par_heure.csv",
    header=["taux_disponibilite_moyen"]
)

print("\n🚲 Taux moyen de disponibilité des vélos par heure :")
print(moyenne_velo_par_heure)

# Graphique vélo
plt.figure(figsize=(10, 5))
plt.plot(
    moyenne_velo_par_heure.index,
    moyenne_velo_par_heure.values,
    marker="o"
)
plt.title("Disponibilité moyenne des vélos par heure")
plt.xlabel("Heure")
plt.ylabel("Disponibilité (%)")
plt.xticks(range(0, 24))
plt.grid(True)
plt.show()







# pour le graphique comparative 
import pandas as pd
import matplotlib.pyplot as plt

# ===== PARKING VOITURE =====
df_voiture = pd.read_csv(
    "parkings_voiture.csv",
    names=["datetime", "parking", "available", "total"]
)

df_voiture["datetime"] = pd.to_datetime(df_voiture["datetime"], errors="coerce")
df_voiture = df_voiture.dropna()

df_voiture["heure"] = df_voiture["datetime"].dt.hour

df_voiture["taux_saturation"] = (
    (df_voiture["total"] - df_voiture["available"])
    / df_voiture["total"] * 100
)

moyenne_voiture_par_heure = (
    df_voiture
    .groupby("heure")["taux_saturation"]
    .mean()
)

# Sauvegarde CSV
moyenne_voiture_par_heure.to_csv(
    "comparaison_voiture_saturation_par_heure.csv",
    header=["taux_saturation_moyen"]
)

# ===== PARKING VÉLO =====
df_velo = pd.read_csv(
    "parkings_velo.csv",
    names=["datetime", "station", "available", "total"]
)

df_velo["datetime"] = pd.to_datetime(df_velo["datetime"], errors="coerce")
df_velo = df_velo.dropna()

df_velo["heure"] = df_velo["datetime"].dt.hour

df_velo["taux_disponibilite"] = (
    df_velo["available"] / df_velo["total"] * 100
)

moyenne_velo_par_heure = (
    df_velo
    .groupby("heure")["taux_disponibilite"]
    .mean()
)

# Sauvegarde CSV
moyenne_velo_par_heure.to_csv(
    "comparaison_velo_disponibilite_par_heure.csv",
    header=["taux_disponibilite_moyen"]
)

# ===== GRAPHIQUE COMPARATIF =====
plt.figure(figsize=(10,5))

plt.plot(
    moyenne_voiture_par_heure.index,
    moyenne_voiture_par_heure.values,
    marker="o",
    label="Saturation parkings voiture (%)"
)

plt.plot(
    moyenne_velo_par_heure.index,
    moyenne_velo_par_heure.values,
    marker="s",
    label="Disponibilité vélos (%)"
)

plt.xlabel("Heure de la journée")
plt.ylabel("Taux (%)")
plt.title("Comparaison voiture vs vélo selon l'heure")
plt.xticks(range(0,24))
plt.grid(True)
plt.legend()

plt.show()


# correlation
import pandas as pd
import matplotlib.pyplot as plt

# ===== DONNÉES VOITURE =====
df_voiture = pd.read_csv(
    "parkings_voiture.csv",
    names=["datetime", "parking", "available", "total"]
)

df_voiture["datetime"] = pd.to_datetime(df_voiture["datetime"], errors="coerce")
df_voiture = df_voiture.dropna()

df_voiture["heure"] = df_voiture["datetime"].dt.hour

df_voiture["taux_saturation"] = (
    (df_voiture["total"] - df_voiture["available"])
    / df_voiture["total"] * 100
)

voiture_par_heure = (
    df_voiture.groupby("heure")["taux_saturation"]
    .mean()
)

# ===== DONNÉES VÉLO =====
df_velo = pd.read_csv(
    "parkings_velo.csv",
    names=["datetime", "station", "available", "total"]
)

df_velo["datetime"] = pd.to_datetime(df_velo["datetime"], errors="coerce")
df_velo = df_velo.dropna()

df_velo["heure"] = df_velo["datetime"].dt.hour

df_velo["taux_disponibilite"] = (
    df_velo["available"] / df_velo["total"] * 100
)

velo_par_heure = (
    df_velo.groupby("heure")["taux_disponibilite"]
    .mean()
)

# ===== FUSION DES DONNÉES =====
df_corr = pd.concat(
    [voiture_par_heure, velo_par_heure],
    axis=1
)

df_corr.columns = [
    "taux_saturation_voiture",
    "taux_disponibilite_velo"
]

# Sauvegarde CSV
df_corr.to_csv("correlation_voiture_velo_par_heure.csv")

print("📊 Données pour corrélation :")
print(df_corr)

# ===== CALCUL DE LA CORRÉLATION =====
correlation = df_corr.corr().iloc[0, 1]

print(f"\n🔗 Coefficient de corrélation voiture ↔ vélo : {correlation:.3f}")

# ===== GRAPHIQUE DE CORRÉLATION =====
plt.figure(figsize=(7,5))

plt.scatter(
    df_corr["taux_saturation_voiture"],
    df_corr["taux_disponibilite_velo"]
)

plt.xlabel("Saturation parkings voiture (%)")
plt.ylabel("Disponibilité vélos (%)")
plt.title("Corrélation entre saturation voiture et disponibilité vélo")
plt.grid(True)

plt.show()






# heure critiques multimodale

import pandas as pd

# ===== DONNÉES VOITURE =====
df_voiture = pd.read_csv(
    "parkings_voiture.csv",
    names=["datetime", "parking", "available", "total"]
)

df_voiture["datetime"] = pd.to_datetime(df_voiture["datetime"], errors="coerce")
df_voiture = df_voiture.dropna()

df_voiture["heure"] = df_voiture["datetime"].dt.hour

df_voiture["taux_saturation"] = (
    (df_voiture["total"] - df_voiture["available"])
    / df_voiture["total"] * 100
)

voiture_par_heure = (
    df_voiture.groupby("heure")["taux_saturation"]
    .mean()
)

# ===== DONNÉES VÉLO =====
df_velo = pd.read_csv(
    "parkings_velo.csv",
    names=["datetime", "station", "available", "total"]
)

df_velo["datetime"] = pd.to_datetime(df_velo["datetime"], errors="coerce")
df_velo = df_velo.dropna()

df_velo["heure"] = df_velo["datetime"].dt.hour

df_velo["taux_disponibilite"] = (
    df_velo["available"] / df_velo["total"] * 100
)

velo_par_heure = (
    df_velo.groupby("heure")["taux_disponibilite"]
    .mean()
)

# ===== FUSION =====
df_multi = pd.concat(
    [voiture_par_heure, velo_par_heure],
    axis=1
)

df_multi.columns = [
    "saturation_voiture",
    "disponibilite_velo"
]

# ===== SEUILS CRITIQUES =====
seuil_saturation = df_multi["saturation_voiture"].mean()
seuil_disponibilite = df_multi["disponibilite_velo"].mean()

# ===== HEURES CRITIQUES =====
df_multi["heure_critique"] = (
    (df_multi["saturation_voiture"] >= seuil_saturation)
    &
    (df_multi["disponibilite_velo"] <= seuil_disponibilite)
)

# Sauvegarde CSV
df_multi.to_csv("heures_critiques_multimodales.csv")

print("🚦 Analyse multimodale par heure :")
print(df_multi)

print("\n⏰ Heures critiques multimodales :")
print(df_multi[df_multi["heure_critique"] == True])








# # ===== ANALYSE PAR JOUR – VOITURE =====
# --- Saturation moyenne par jour (voiture) ---
df_voiture["jour_semaine"] = df_voiture["datetime"].dt.day_name()
jours_map = {
    "Monday": "lundi",
    "Tuesday": "mardi",
    "Wednesday": "mercredi",
    "Thursday": "jeudi",
    "Friday": "vendredi",
    "Saturday": "samedi",
    "Sunday": "dimanche"
}

df_voiture["jour_semaine"] = df_voiture["jour_semaine"].map(jours_map)
ordre_jours = [
    "vendredi", "samedi", "dimanche",
    "lundi", "mardi", "mercredi", "jeudi"
]

voiture_par_jour = (
    df_voiture
    .groupby("jour_semaine")["taux_saturation"]
    .mean()
    .reindex(ordre_jours)
)

print(voiture_par_jour)
print(df_voiture[["datetime", "jour_semaine", "taux_saturation"]].head(10))

ordre_jours = [
    "vendredi", "samedi", "dimanche",
    "lundi", "mardi", "mercredi", "jeudi"
]

voiture_par_jour = (
    df_voiture
    .groupby("jour_semaine")["taux_saturation"]
    .mean()
    .reindex(ordre_jours)
)

# Conversion en DataFrame pour export
df_voiture_par_jour = voiture_par_jour.reset_index()
df_voiture_par_jour.columns = ["jour_semaine", "saturation_moyenne"]

# 📁 Création du fichier CSV
df_voiture_par_jour.to_csv(
    "saturation_voiture_par_jour.csv",
    index=False
)

print("🚗 Saturation moyenne par jour (voiture) :")
print(df_voiture_par_jour)
import matplotlib.pyplot as plt

plt.figure(figsize=(9,5))
plt.bar(
    df_voiture_par_jour["jour_semaine"],
    df_voiture_par_jour["saturation_moyenne"]
)

plt.title("Saturation moyenne des parkings voiture par jour")
plt.xlabel("Jour de la semaine")
plt.ylabel("Saturation moyenne (%)")
plt.grid(axis="y")

plt.show()


# # --- Saturation moyenne par jour (velo) ---
df_velo = df_velo.dropna(subset=["datetime", "available", "total"])
df_velo = df_velo[df_velo["total"] > 0]

df_velo["jour_semaine"] = df_velo["datetime"].dt.day_name()
df_velo["jour_semaine"] = df_velo["jour_semaine"].map(jours_map)

velo_par_jour = (
    df_velo
    .groupby("jour_semaine")["taux_disponibilite"]
    .mean()
    .reindex(ordre_jours)
)

df_velo_par_jour = velo_par_jour.reset_index()
df_velo_par_jour.columns = ["jour_semaine", "disponibilite_moyenne"]

df_velo_par_jour.to_csv(
    "disponibilite_velo_par_jour.csv",
    index=False
)

print("🚲 Disponibilité moyenne par jour (vélo) :")
print(df_velo_par_jour)
plt.figure(figsize=(9,5))
plt.bar(
    df_velo_par_jour["jour_semaine"],
    df_velo_par_jour["disponibilite_moyenne"]
)

plt.title("Disponibilité moyenne des vélos par jour")
plt.xlabel("Jour de la semaine")
plt.ylabel("Disponibilité moyenne (%)")
plt.grid(axis="y")

plt.show()




# detection des pic
# --- Détection des pics voiture ---

# Filtrer heures matin et soir
pic_matin_voiture = df_voiture[df_voiture["heure"].between(7, 10)]
pic_soir_voiture = df_voiture[df_voiture["heure"].between(16, 19)]

# Moyenne de saturation
saturation_matin = pic_matin_voiture["taux_saturation"].mean()
saturation_soir = pic_soir_voiture["taux_saturation"].mean()

df_pic_voiture = pd.DataFrame({
    "periode": ["Matin (7h-10h)", "Soir (16h-19h)"],
    "saturation_moyenne": [saturation_matin, saturation_soir]
})

# Export CSV
df_pic_voiture.to_csv(
    "pics_voiture_matin_soir.csv",
    index=False
)

print("🚗 Pics de saturation voiture :")
print(df_pic_voiture)



import matplotlib.pyplot as plt

plt.figure(figsize=(6,4))
plt.bar(
    df_pic_voiture["periode"],
    df_pic_voiture["saturation_moyenne"]
)

plt.title("Pics de saturation des parkings voiture")
plt.ylabel("Saturation moyenne (%)")
plt.grid(axis="y")

plt.show()


# --- Détection des pics vélo ---

pic_matin_velo = df_velo[df_velo["heure"].between(7, 10)]
pic_soir_velo = df_velo[df_velo["heure"].between(16, 19)]

dispo_matin = pic_matin_velo["taux_disponibilite"].mean()
dispo_soir = pic_soir_velo["taux_disponibilite"].mean()

df_pic_velo = pd.DataFrame({
    "periode": ["Matin (7h-10h)", "Soir (16h-19h)"],
    "disponibilite_moyenne": [dispo_matin, dispo_soir]
})

# Export CSV
df_pic_velo.to_csv(
    "pics_velo_matin_soir.csv",
    index=False
)

print("🚲 Pics de disponibilité vélo :")
print(df_pic_velo)

plt.figure(figsize=(6,4))
plt.bar(
    df_pic_velo["periode"],
    df_pic_velo["disponibilite_moyenne"]
)

plt.title("Disponibilité moyenne des vélos (pics horaires)")
plt.ylabel("Disponibilité (%)")
plt.grid(axis="y")

plt.show()



# --- Comparaison voiture vs vélo (pics horaires) ---

import pandas as pd
import matplotlib.pyplot as plt

# Création DataFrame comparatif
df_comparaison = pd.DataFrame({
    "periode": ["Matin (7h-10h)", "Soir (16h-19h)"],
    "voiture_saturation": [
        df_pic_voiture.loc[0, "saturation_moyenne"],
        df_pic_voiture.loc[1, "saturation_moyenne"]
    ],
    "velo_indisponibilite": [
        100 - df_pic_velo.loc[0, "disponibilite_moyenne"],
        100 - df_pic_velo.loc[1, "disponibilite_moyenne"]
    ]
})

# Export CSV
df_comparaison.to_csv(
    "comparaison_voiture_velo_pics.csv",
    index=False
)

print("📊 Comparaison voiture vs vélo (pics horaires) :")
print(df_comparaison)

# Graphique
plt.figure(figsize=(7,5))
plt.plot(
    df_comparaison["periode"],
    df_comparaison["voiture_saturation"],
    marker="o",
    label="Saturation voiture (%)"
)
plt.plot(
    df_comparaison["periode"],
    df_comparaison["velo_indisponibilite"],
    marker="o",
    label="Indisponibilité vélo (%)"
)

plt.title("Comparaison multimodale aux heures de pointe")
plt.ylabel("Taux (%)")
plt.grid(True)
plt.legend()
plt.show()


# --- Indicateur d’aide à la décision ---

df_comparaison["indice_pression_multimodale"] = (
    df_comparaison["voiture_saturation"]
    + df_comparaison["velo_indisponibilite"]
) / 2

# Export CSV
df_comparaison.to_csv(
    "indicateur_pression_multimodale.csv",
    index=False
)

print("🚦 Indicateur de pression multimodale :")
print(df_comparaison)



import pandas as pd
import matplotlib.pyplot as plt

# ===============================
# 🚗 PARKINGS VOITURE
# ===============================

# 1️⃣ Lecture du fichier
df_voiture = pd.read_csv(
    "parkings_voiture.csv",
    sep=",",
    names=["datetime", "parking", "available", "total"]
)

# 2️⃣ Conversion datetime
df_voiture["datetime"] = pd.to_datetime(df_voiture["datetime"], errors="coerce")

# 3️⃣ Nettoyage
df_voiture = df_voiture.dropna(subset=["datetime", "available", "total"])

# 4️⃣ Calcul du taux d’occupation (PAR LIGNE)
df_voiture["taux_occupation"] = (
    (df_voiture["total"] - df_voiture["available"])
    / df_voiture["total"] * 100
).round(2)

# 5️⃣ Extraction jour et heure
df_voiture["jour"] = df_voiture["datetime"].dt.date
df_voiture["heure"] = df_voiture["datetime"].dt.hour

# 🔍 Vérification
print(df_voiture.head())
print(df_voiture.columns)

# ===============================
# 📊 Variation horaire par parking
# ===============================

moyenne_parking_heure = (
    df_voiture
    .groupby(["parking", "heure"])["taux_occupation"]
    .mean()
    .reset_index()
)

# Export CSV (important pour le rapport)
moyenne_parking_heure.to_csv(
    "voiture_variation_horaire_par_parking.csv",
    index=False
)

print(moyenne_parking_heure.head())


plt.figure(figsize=(12, 6))

for parking in moyenne_parking_heure["parking"].unique():
    data = moyenne_parking_heure[
        moyenne_parking_heure["parking"] == parking
    ]
    plt.plot(
        data["heure"],
        data["taux_occupation"],
        marker="o",
        label=parking
    )

plt.title("Variation horaire du taux d’occupation par parking")
plt.xlabel("Heure")
plt.ylabel("Taux d’occupation (%)")
plt.xticks(range(0, 24))
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()




df_velo["taux_occupation"] = (
    (df_velo["total"] - df_velo["available"]) / df_velo["total"]
) * 100
moyenne_station_heure = (
    df_velo
    .groupby(["station", "heure"])["taux_occupation"]
    .mean()
    .reset_index()
)
plt.figure(figsize=(12, 6))

for station in moyenne_station_heure["station"].unique():
    data = moyenne_station_heure[moyenne_station_heure["station"] == station]
    plt.plot(
        data["heure"],
        data["taux_occupation"],
        marker="o",
        label=station
    )

plt.title("Variation horaire du taux d’occupation par station vélo")
plt.xlabel("Heure")
plt.ylabel("Taux d’occupation (%)")
plt.xticks(range(0, 24))
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()


