import matplotlib.pyplot as plt
import os
import re

# 1. Création du dossier pour stocker les images
dossier = "graphiques_parkings"
if not os.path.exists(dossier):
    os.makedirs(dossier)

# 2. Lecture et extraction des données de sea100.txt
print("Lecture de sea100.txt...")
with open("sea100.txt", "r", encoding="utf-8") as f:
    contenu = f.read()

def extraire(nom_var, texte):
    pattern = rf"{nom_var}\s*=\s*\[(.*?)\]"
    match = re.search(pattern, texte, re.DOTALL)
    if match:
        return [i.strip().strip("'").strip('"') for i in match.group(1).split(",")]
    return []

types = extraire("type", contenu)
noms = extraire("nom", contenu)
dates = extraire("date", contenu)
libres = extraire("libres", contenu)

# 3. Organisation des données par parking
data_parkings = {}
for i in range(len(noms)):
    nom = noms[i]
    if nom not in data_parkings:
        data_parkings[nom] = {"type": types[i], "dates": [], "libres": []}
    data_parkings[nom]["dates"].append(dates[i])
    data_parkings[nom]["libres"].append(int(libres[i]))

print(f"Génération de {len(data_parkings)} graphiques...")

# 4. Boucle pour créer et enregistrer chaque image
for nom, info in data_parkings.items():
    plt.figure(figsize=(12, 6))

    # On trace la courbe
    plt.plot(info["dates"], info["libres"], color='blue', linewidth=1.5)

    # Personnalisation du titre et des axes
    plt.title(f"Évolution {info['type']} : {nom}", fontsize=14, fontweight='bold')
    plt.xlabel("Date et Heure", fontsize=10)
    plt.ylabel("Places Libres", fontsize=10)

    # Configuration de l'axe X (on affiche peu de dates pour que ce soit lisible)
    n = len(info["dates"])
    step = max(1, n // 10) # Affiche environ 10 étiquettes
    plt.xticks(info["dates"][::step], rotation=45, ha='right', fontsize=8)

    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()

    # Nettoyage du nom pour le fichier (enlève les caractères spéciaux)
    nom_fichier = f"{info['type']}_{nom}".replace(" ", "_").replace("/", "-")
    chemin_image = os.path.join(dossier, f"{nom_fichier}.png")

    # Sauvegarde
    plt.savefig(chemin_image)
    plt.close() # Ferme la figure pour libérer la mémoire
    print(f"Image enregistrée : {nom_fichier}.png")

print(f"\n Terminé ! Toutes les images sont dans le dossier : {dossier}")