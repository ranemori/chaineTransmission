
# Chaine Transmission

## Utilité de l'application
Cette application permet de simuler une chaîne de transmission audio numérique de bout en bout. Elle est conçue pour l'enseignement, la démonstration ou l'expérimentation des concepts de transmission numérique du signal audio.

## Que fait l'application ?
L'application propose une interface interactive (via Streamlit) pour :
- Enregistrer ou importer un fichier audio (WAV)
- Appliquer des filtres (passe-bas, passe-haut, passe-bande, réjecteur de bande) sur le signal
- Moduler le signal audio (ASK, FSK, PSK)
- Ajouter du bruit (SNR paramétrable) pour simuler un canal bruité
- Démoduler et filtrer le signal reçu
- Visualiser les séquences binaires émises et reçues, ainsi que les signaux audio avant/après transmission
- Calculer et afficher le taux d'erreur binaire (BER) entre l'émission et la réception

Cette simulation permet d'observer l'impact des différents paramètres (filtrage, modulation, bruit) sur la qualité de la transmission audio numérique.

## Description
Chaine Transmission is a project that aims to provide a framework for managing and processing transmission chains in various applications. It focuses on efficiency and ease of use, allowing users to implement and customize their transmission logic seamlessly.

## Installation
To install the project, clone the repository and install the required dependencies:

```bash
git clone https://github.com/ranemori/chaineTransmission.git
cd chaineTransmission
```

## Usage
To run the application, execute the following command:

```bash
python src/main.py
```

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.