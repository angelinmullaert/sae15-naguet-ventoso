import requests
import time
from datetime import datetime
import json
import os  # Nécessaire pour bien placer les fichiers

# URL des services
URL_PARKING = "https://portail-api-data.montpellier3m.fr/offstreetparking?limit=1000"
URL_BIKE = "https://portail-api-data.montpellier3m.fr/bikestation?limit=1000"

def get_all_data(url):
    try:
        # Timeout ajouté pour éviter que le script bloque si internet coupe
        response = requests.get(url, timeout=20)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Erreur requête : {response.status_code}")
    except Exception as e:
        print(f"Erreur réseau : {e}")
    return None

def sauvegarder_donnees_combinees(parkings_data, bikes_data, fichier_json, fichier_texte):
    maintenant = datetime.now()
    date_actuelle = maintenant.strftime("%d/%m/%Y")
    heure_actuelle = maintenant.strftime("%H:%M:%S")

    # Structure de l'enregistrement pour ce moment T
    enregistrement = {
        "timestamp": maintenant.isoformat(),
        "date": date_actuelle,
        "heure": heure_actuelle,
        "parkings_voitures": [],
        "parkings_velos": []
    }

    # 1. Écriture dans le fichier TEXTE
    with open(fichier_texte, "a", encoding="utf-8") as file_texte:
        if parkings_data:
            for item in parkings_data:
                nom = item.get("name", {}).get("value", "Non spécifié")
                places_libres = item.get("availableSpotNumber", {}).get("value", "N/A")
                places_totales = item.get("totalSpotNumber", {}).get("value", "N/A")
                
                file_texte.write(
                    f"Type : Parking voiture | Nom : {nom} | {date_actuelle} {heure_actuelle} | "
                    f"Total : {places_totales} | Libres : {places_libres}\n"
                )
                
                enregistrement["parkings_voitures"].append({
                    "nom": nom,
                    "places_libres": places_libres,
                    "places_totales": places_totales
                })

        if bikes_data:
            for item in bikes_data:
                nom = item.get("address", {}).get("value", {}).get("streetAddress", "Non spécifié")
                places_libres = item.get("freeSlotNumber", {}).get("value", "N/A")
                places_totales = item.get("totalSlotNumber", {}).get("value", "N/A")
                
                file_texte.write(
                    f"Type : Parking vélo | Nom : {nom} | {date_actuelle} {heure_actuelle} | "
                    f"Total : {places_totales} | Libres : {places_libres}\n"
                )
                
                enregistrement["parkings_velos"].append({
                    "nom": nom,
                    "places_libres": places_libres,
                    "places_totales": places_totales
                })

    # 2. Écriture dans le fichier JSON (Mode 'append' ligne par ligne)
    with open(fichier_json, "a", encoding="utf-8") as file_json:
        json.dump(enregistrement, file_json, ensure_ascii=False)
        file_json.write("\n")

def suivre_occupation():
    # --- CONFIGURATION TEMPORELLE ---
    Te = 3600                 # 1 heure = 3600 secondes
    duree_acquisition = 7 * 24 * 3600  # 7 jours en secondes (604 800 sec)
    
    # --- CONFIGURATION FICHIERS ---
    # Récupère le dossier où se trouve ce script python
    dossier_script = os.path.dirname(os.path.abspath(__file__))
    
    # Crée les chemins complets
    nom_json = "donnees_montpellier_7jours.jsonl"
    nom_txt = "donnees_montpellier_7jours.txt"
    
    fichier_json = os.path.join(dossier_script, nom_json)
    fichier_texte = os.path.join(dossier_script, nom_txt)

    print(f"--- Démarrage de l'acquisition sur 7 jours ---")
    print(f"Les fichiers seront enregistrés ici : {dossier_script}")
    print(f"Intervalle : Toutes les {Te/60} minutes")
    
    start_time = time.time()
    
    while time.time() - start_time < duree_acquisition:
        cycle_start = time.time()
        
        print(f"Récupération des données... {datetime.now().strftime('%H:%M:%S')}")
        parkings_data = get_all_data(URL_PARKING)
        bikes_data = get_all_data(URL_BIKE)

        if parkings_data or bikes_data:
            sauvegarder_donnees_combinees(parkings_data, bikes_data, fichier_json, fichier_texte)
            print(" -> Sauvegarde OK.")
        else:
            print(" -> Échec récupération (API inaccessible ?)")

        # Calcul du temps d'attente précis pour rester calé sur l'heure
        temps_execution = time.time() - cycle_start
        temps_attente = Te - temps_execution
        
        if temps_attente > 0:
            time.sleep(temps_attente)

    print("Fin de l'acquisition des données (7 jours écoulés).")

if __name__ == "__main__":
    suivre_occupation()