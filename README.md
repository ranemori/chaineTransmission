# Simulation Transmission Audio Numérique

## Description
Cette application permet de **simuler une chaîne complète de transmission numérique appliquée à un signal audio**, à travers une **Interface Homme-Machine (IHM)** interactive développée en **Python avec Streamlit**.

L’objectif est de visualiser, manipuler et comprendre les différentes étapes d’un système de communication numérique :  
de l’émission du signal audio jusqu’à sa réception, en tenant compte du **bruit**, de la **modulation**, du **filtrage** et du **taux d’erreur**.

---

## Démonstration vidéo
https://github.com/user-attachments/assets/09c1d9e1-36cc-42b0-a71e-43d363a9d265


---

## Objectifs pédagogiques
- Comprendre le fonctionnement d’une chaîne de transmission numérique
- Observer l’impact du bruit sur la qualité du signal
- Comparer différentes techniques de modulation
- Analyser les erreurs de transmission (BER)

---

##  Schéma général de la chaîne de transmission
La chaîne simulée comprend les étapes suivantes :

1. Acquisition du signal audio (.wav)
2. Échantillonnage et quantification
3. Codage binaire
4. Codage de ligne (NRZ)
5. Filtrage d’émission
6. Modulation numérique (ASK, FSK, PSK)
7. Canal bruité (bruit blanc gaussien)
8. Démodulation
9. Filtrage de réception
10. Décision binaire
11. Calcul du taux d’erreur (BER)

---

##  Interface Homme-Machine (IHM)

L’application est organisée en **4 modules principaux** :

### 🔹 1. Envoi du signal (Send)
- Enregistrement ou chargement d’un fichier audio `.wav`
- Choix du filtre d’émission
- Sélection du type de modulation (ASK, FSK, PSK)

### 🔹 2. Ajout de bruit (Noise)
- Simulation d’un canal bruité
- Réglage du **SNR** (0 à 50 dB)
- Visualisation de l’impact du bruit

### 🔹 3. Réception (Receive)
- Démodulation selon la méthode choisie
- Filtrage de réception
- Reconstruction du signal audio
- Écoute du signal reçu

### 🔹 4. Visualisation
- Affichage des bits émis et reçus
- Graphiques des signaux (émission vs réception)
- Calcul automatique :
  - Nombre de bits erronés
  - Taux d’erreur (BER)



(⚠️ Remplacer le lien par celui généré via **GitHub Issues → upload mp4**)

