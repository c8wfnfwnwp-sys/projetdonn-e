import pandas as pd
import matplotlib.pyplot as plt

# # Chargement
# df_voiture = pd.read_csv(
#     "parkings_voiture.csv",
#     names=["datetime", "parking", "available", "total"]
# )

# # Nettoyage
# df_voiture["datetime"] = pd.to_datetime(df_voiture["datetime"], errors="coerce")
# df_voiture = df_voiture.dropna()

# # Variables temporelles
# df_voiture["jour"] = df_voiture["datetime"].dt.date
# df_voiture["jour_semaine"] = df_voiture["datetime"].dt.day_name()
# df_voiture["heure"] = df_voiture["datetime"].dt.hour

# # Taux d’occupation
# df_voiture["taux_occupation"] = (
#     (df_voiture["total"] - df_voiture["available"])
#     / df_voiture["total"] * 100
# )


# stats_parking = (
#     df_voiture
#     .groupby("parking")["taux_occupation"]
#     .agg(
#         moyenne="mean",
#         ecart_type="std",
#         variance="var",
#         min="min",
#         max="max"
#     )
#     .round(2)
# )

# print(stats_parking)
# stats_parking.to_csv("stats_parking_voiture.csv")



# moyenne_horaire_parking = (
#     df_voiture
#     .groupby(["parking", "heure"])["taux_occupation"]
#     .mean()
#     .reset_index()
# )

# moyenne_horaire_parking.to_csv(
#     "taux_occupation_horaire_parking.csv",
#     index=False
# )


# for parking in moyenne_horaire_parking["parking"].unique():
#     data = moyenne_horaire_parking[
#         moyenne_horaire_parking["parking"] == parking
#     ]

#     plt.figure(figsize=(9, 4))
#     plt.plot(
#         data["heure"],
#         data["taux_occupation"],
#         marker="o"
#     )

#     plt.title(f"Taux d’occupation horaire – Parking {parking}")
#     plt.xlabel("Heure")
#     plt.ylabel("Taux d’occupation (%)")
#     plt.xticks(range(0, 24))
#     plt.grid(True)
#     plt.tight_layout()

#     plt.savefig(f"parking_{parking}_horaire.png")
#     plt.show()



# seuil_saturation = 90

# heures_critiques = (
#     df_voiture[df_voiture["taux_occupation"] >= seuil_saturation]
#     .groupby(["parking", "heure"])
#     .size()
#     .reset_index(name="frequence")
# )

# heures_critiques.to_csv(
#     "heures_critiques_parking.csv",
#     index=False
# )

# print(heures_critiques)


# variation_jour = (
#     df_voiture
#     .groupby(["parking", "jour_semaine"])["taux_occupation"]
#     .mean()
#     .reset_index()
# )

# variation_jour.to_csv("variation_jour_parking.csv", index=False)





# import pandas as pd
# import matplotlib.pyplot as plt
# import os

# # =========================
# # 1) Chargement + nettoyage
# # =========================
# df_velo = pd.read_csv(
#     "parkings_velo.csv",
#     names=["datetime", "station", "available", "total"]
# )

# df_velo["datetime"] = pd.to_datetime(df_velo["datetime"], errors="coerce")
# df_velo = df_velo.dropna(subset=["datetime", "station", "available", "total"])

# df_velo["jour"] = df_velo["datetime"].dt.date
# df_velo["jour_semaine"] = df_velo["datetime"].dt.day_name()
# df_velo["heure"] = df_velo["datetime"].dt.hour

# # =========================
# # 2) Indicateurs principaux
# # =========================
# # % de vélos disponibles (plus c'est haut, plus on trouve un vélo)
# df_velo["taux_disponibilite_velo"] = (df_velo["available"] / df_velo["total"] * 100).round(2)

# # % d'occupation de la station en vélos (inverse)
# df_velo["taux_occupation_velo"] = (100 - df_velo["taux_disponibilite_velo"]).round(2)

# # =========================
# # 3) Stats par station (moy, std, var, min, max)
# # =========================
# stats_station = (
#     df_velo
#     .groupby("station")["taux_disponibilite_velo"]
#     .agg(
#         moyenne="mean",
#         ecart_type="std",
#         variance="var",
#         min="min",
#         max="max"
#     )
#     .round(2)
#     .sort_values("moyenne", ascending=True)  # tri : stations les plus "en panne de vélos" en haut
# )

# print("🚲 Stats par station (disponibilité vélo %) :")
# print(stats_station)

# stats_station.to_csv("velo_stats_station_disponibilite.csv")

# # =========================
# # 4) Profil horaire par station
# # =========================
# profil_horaire_station = (
#     df_velo
#     .groupby(["station", "heure"])["taux_disponibilite_velo"]
#     .mean()
#     .reset_index()
# )

# profil_horaire_station.to_csv("velo_profil_horaire_par_station.csv", index=False)

# # =========================
# # 5) Profil jour_semaine par station
# # =========================
# profil_jour_station = (
#     df_velo
#     .groupby(["station", "jour_semaine"])["taux_disponibilite_velo"]
#     .mean()
#     .reset_index()
# )

# profil_jour_station.to_csv("velo_profil_jour_par_station.csv", index=False)

# # =========================
# # 6) Heures critiques : station "vide"
# # =========================
# # Exemple : station critique si disponibilité < 10% (moins de 10% de vélos dispo)
# seuil_critique = 10

# heures_critiques_station = (
#     df_velo[df_velo["taux_disponibilite_velo"] <= seuil_critique]
#     .groupby(["station", "heure"])
#     .size()
#     .reset_index(name="frequence")
#     .sort_values(["frequence"], ascending=False)
# )

# print("\n⚠️ Heures critiques (disponibilité <= 10%) :")
# print(heures_critiques_station.head(30))

# heures_critiques_station.to_csv("velo_heures_critiques_station.csv", index=False)

# # =========================
# # 7) Graphes : courbe horaire par station (1 station = 1 figure)
# # =========================
# os.makedirs("graphs_velo", exist_ok=True)

# stations = profil_horaire_station["station"].unique()

# for st in stations:
#     data = profil_horaire_station[profil_horaire_station["station"] == st]

#     plt.figure(figsize=(9, 4))
#     plt.plot(data["heure"], data["taux_disponibilite_velo"], marker="o")

#     plt.title(f"Disponibilité moyenne des vélos – Station {st}")
#     plt.xlabel("Heure")
#     plt.ylabel("Vélos disponibles (%)")
#     plt.xticks(range(0, 24))
#     plt.grid(True)
#     plt.tight_layout()

#     # Nom de fichier safe
#     safe_name = "".join(c if c.isalnum() else "_" for c in st)[:50]
#     plt.savefig(f"graphs_velo/velo_{safe_name}_horaire.png")
#     plt.close()

# print("\n✅ Graphes enregistrés dans le dossier: graphs_velo/")






import pandas as pd
import numpy as np
import requests
import matplotlib.pyplot as plt

BASE_URL = "https://portail-api-data.montpellier3m.fr"

# -----------------------------
# 0) Utils : distance (Haversine)
# -----------------------------
def haversine_km(lon1, lat1, lon2, lat2):
    R = 6371.0
    lon1, lat1, lon2, lat2 = map(np.radians, [lon1, lat1, lon2, lat2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = np.sin(dlat/2.0)**2 + np.cos(lat1)*np.cos(lat2)*np.sin(dlon/2.0)**2
    c = 2*np.arcsin(np.sqrt(a))
    return R * c

# -----------------------------
# 1) Charger les LOGS voiture + vélo
# -----------------------------
df_voiture = pd.read_csv(
    "parkings_voiture.csv",
    sep=",",
    names=["datetime", "parking", "available", "total"],
    encoding="utf-8",
)

df_voiture["datetime"] = pd.to_datetime(df_voiture["datetime"], errors="coerce")
df_voiture = df_voiture.dropna(subset=["datetime", "available", "total"])

df_voiture["saturation"] = (
    (df_voiture["total"] - df_voiture["available"]) / df_voiture["total"] * 100
).round(2)

df_voiture["hour"] = df_voiture["datetime"].dt.floor("H")


df_velo = pd.read_csv(
    "parkings_velo.csv",
    sep=",",
    names=["datetime", "station", "available", "total"],
    encoding="utf-8",
)

df_velo["datetime"] = pd.to_datetime(df_velo["datetime"], errors="coerce")
df_velo = df_velo.dropna(subset=["datetime", "available", "total"])

# ici "available" = nb vélos dispo → disponibilité vélo (%)
df_velo["dispo_velo"] = (df_velo["available"] / df_velo["total"] * 100).round(2)
df_velo["hour"] = df_velo["datetime"].dt.floor("H")

# -----------------------------
# 2) Récupérer positions GPS (API)
# -----------------------------
def fetch_parkings_positions():
    r = requests.get(f"{BASE_URL}/offstreetparking", timeout=20)
    r.raise_for_status()
    data = r.json()
    rows = []
    for p in data:
        name = p["name"]["value"]
        lon, lat = p["location"]["value"]["coordinates"]
        rows.append({"parking": name, "lon": lon, "lat": lat})
    return pd.DataFrame(rows)

def fetch_stations_positions():
    r = requests.get(f"{BASE_URL}/bikestation", timeout=20)
    r.raise_for_status()
    data = r.json()
    rows = []
    for s in data:
        # station = streetAddress (comme tes logs)
        station = s["address"]["value"].get("streetAddress", s["id"])
        lon, lat = s["location"]["value"]["coordinates"]
        rows.append({"station": station, "lon": lon, "lat": lat})
    return pd.DataFrame(rows)

pos_parking = fetch_parkings_positions()
pos_station = fetch_stations_positions()

# Sauvegarde pour ton repo GitHub (utile dans le rapport)
pos_parking.to_csv("positions_parkings.csv", index=False, encoding="utf-8")
pos_station.to_csv("positions_stations_velo.csv", index=False, encoding="utf-8")

# -----------------------------
# 3) Associer chaque parking → k stations les + proches
# -----------------------------
K = 3  # 1,2 ou 3 stations proches (mieux que 1 seule)

pairs = []
for _, p in pos_parking.iterrows():
    dists = haversine_km(p["lon"], p["lat"], pos_station["lon"].values, pos_station["lat"].values)
    tmp = pos_station.copy()
    tmp["distance_km"] = dists
    tmp = tmp.sort_values("distance_km").head(K)
    for _, s in tmp.iterrows():
        pairs.append({
            "parking": p["parking"],
            "station": s["station"],
            "distance_km": float(s["distance_km"])
        })

map_parking_station = pd.DataFrame(pairs).sort_values(["parking", "distance_km"])
map_parking_station.to_csv("mapping_parking_station_proches.csv", index=False, encoding="utf-8")

print("✅ Mapping parking → stations proches enregistré : mapping_parking_station_proches.csv")

# -----------------------------
# 4) Construire séries horaires (moyenne par heure)
# -----------------------------
# Parking : saturation horaire par parking
park_hour = (
    df_voiture.groupby(["parking", "hour"])["saturation"]
    .mean()
    .reset_index()
)

# Vélo : dispo horaire par station
velo_hour = (
    df_velo.groupby(["station", "hour"])["dispo_velo"]
    .mean()
    .reset_index()
)

# -----------------------------
# 5) Fusionner pour comparer parking et stations proches
# -----------------------------
# On va comparer parking vs "station la plus proche" (rang 1)
closest = map_parking_station.sort_values(["parking", "distance_km"]).groupby("parking").head(1)

merged = (
    park_hour.merge(closest, on="parking", how="inner")
             .merge(velo_hour, on=["station", "hour"], how="inner")
)

# Indicateur multimodal : parking saturé ET vélo faible
# (tu peux ajuster les seuils)
SEUIL_SAT = 70
SEUIL_VELO = 20
merged["critique"] = (merged["saturation"] >= SEUIL_SAT) & (merged["dispo_velo"] <= SEUIL_VELO)

merged.to_csv("relais_voiture_velo_horaire.csv", index=False, encoding="utf-8")
print("✅ Données relais horaires enregistrées : relais_voiture_velo_horaire.csv")

# -----------------------------
# 6) Corrélation + covariance (par parking)
# -----------------------------
stats = []
for parking, g in merged.groupby("parking"):
    if len(g) < 5:
        continue
    corr = g["saturation"].corr(g["dispo_velo"])        # Pearson
    cov = np.cov(g["saturation"], g["dispo_velo"])[0,1] # covariance
    stats.append({
        "parking": parking,
        "station_proche": g["station"].iloc[0],
        "distance_km": g["distance_km"].iloc[0],
        "corr_saturation_vs_dispo_velo": corr,
        "cov_saturation_vs_dispo_velo": cov,
        "n_points": len(g)
    })

df_stats = pd.DataFrame(stats).sort_values("corr_saturation_vs_dispo_velo")
df_stats.to_csv("stats_correlation_parking_velo.csv", index=False, encoding="utf-8")
print("✅ Corrélation/covariance enregistrées : stats_correlation_parking_velo.csv")

# -----------------------------
# 7) Corrélation avec décalage (lag) : -3h..+3h
# -----------------------------
def best_lag_corr(g, max_lag=3):
    # g est une table horaire pour un couple parking-station
    best = {"best_lag_h": 0, "best_corr": np.nan}
    for lag in range(-max_lag, max_lag+1):
        # si lag=+1 : dispo_velo décalée d'1h (vélo "après" la voiture)
        shifted = g.copy()
        shifted["dispo_shift"] = shifted["dispo_velo"].shift(lag)
        c = shifted["saturation"].corr(shifted["dispo_shift"])
        if pd.notna(c) and (pd.isna(best["best_corr"]) or abs(c) > abs(best["best_corr"])):
            best = {"best_lag_h": lag, "best_corr": c}
    return best

lag_rows = []
for parking, g in merged.groupby("parking"):
    g = g.sort_values("hour")
    if len(g) < 8:
        continue
    b = best_lag_corr(g, max_lag=3)
    lag_rows.append({
        "parking": parking,
        "station_proche": g["station"].iloc[0],
        "distance_km": g["distance_km"].iloc[0],
        "best_lag_h": b["best_lag_h"],
        "best_corr": b["best_corr"],
        "n_points": len(g)
    })

df_lag = pd.DataFrame(lag_rows).sort_values("best_corr")
df_lag.to_csv("stats_lag_correlation.csv", index=False, encoding="utf-8")
print("✅ Lag-corr enregistré : stats_lag_correlation.csv")

# -----------------------------
# 8) Heures critiques multimodales (top)
# -----------------------------
critiques = merged[merged["critique"]].sort_values(["parking", "hour"])
critiques.to_csv("heures_critiques_multimodales.csv", index=False, encoding="utf-8")
print("✅ Heures critiques enregistrées : heures_critiques_multimodales.csv")

# -----------------------------
# 9) Graphique exemple : 1 parking (saturation) vs station proche (dispo)
# -----------------------------
import os
import matplotlib.pyplot as plt

# Dossier de sortie
OUTPUT_DIR = "graphes_relais_voiture_velo"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Liste des parkings
parkings = merged["parking"].unique()

for parking in parkings:
    g = merged[merged["parking"] == parking].sort_values("hour")

    # Sécurité : pas assez de points
    if len(g) < 5:
        continue

    station = g["station"].iloc[0]
    distance = g["distance_km"].iloc[0]

    plt.figure(figsize=(12, 5))

    # Saturation voiture
    plt.plot(
        g["hour"],
        g["saturation"],
        marker="o",
        label="Saturation parking voiture (%)"
    )

    # Disponibilité vélo
    plt.plot(
        g["hour"],
        g["dispo_velo"],
        marker="o",
        label="Disponibilité vélo (%)"
    )

    plt.title(
        f"Relais voiture / vélo\n"
        f"Parking : {parking}  ↔  Station : {station} ({distance:.2f} km)"
    )
    plt.xlabel("Heure")
    plt.ylabel("Pourcentage (%)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    # Nom de fichier propre
    fname = parking.replace(" ", "_").replace("/", "_")
    plt.savefig(f"{OUTPUT_DIR}/{fname}_relais_voiture_velo.png", dpi=150)
    plt.close()

print(f"✅ {len(parkings)} graphiques générés dans le dossier : {OUTPUT_DIR}")

