# 🍎 Classification de fruits par CNN

Application web de classification d’images de fruits à l’aide d’un réseau de neurones convolutif (CNN). L’utilisateur sélectionne une image depuis l’interface React ; le backend Django la prétraite, l’envoie au modèle Keras et renvoie la classe prédite avec un score de confiance. Si le score est inférieur au seuil configuré de 75 %, le résultat est indiqué comme « Inconnu ».

Les classes actuellement configurées sont : pomme, banane, cerise, sapotille (chickoo), raisin, kiwi, mangue, orange et fraise.

## 🛠 Stack technique et prérequis

### Technologies

- **Frontend :** React 19, Vite 7, React Router 7, TanStack Query, Axios, Tailwind CSS 4 et Lucide React.
- **Backend :** Python, Django 6, Django REST Framework et django-cors-headers.
- **Machine learning / traitement d’images :** TensorFlow/Keras, NumPy et Pillow (Pillow est requis par Django pour le champ d’image).
- **Base de données :** SQLite, configurée par défaut dans Django.
- **Outils qualité :** ESLint côté frontend ; tests Django côté backend.

### Prérequis

- Python **3.12 ou supérieur**, requis par Django 6. Choisir une version également prise en charge par la version de TensorFlow installée.
- Node.js **20.19+ ou 22.12+** et npm, conformément aux prérequis de Vite 7.
- Git pour cloner le dépôt.
- Espace disque suffisant pour les dépendances et le modèle Keras fourni.

> **Dépendances du modèle :** le fichier [BACKEND/requirements.txt](BACKEND/requirements.txt) ne déclare actuellement ni TensorFlow ni Pillow, alors que le backend les importe. Les commandes ci-dessous les installent explicitement. Vérifiez que les versions de TensorFlow/Keras et NumPy sont compatibles entre elles si pip signale un conflit.

## 🚀 Installation et configuration

### 1. Récupérer le projet

```bash
git clone <URL_DU_DEPOT>
cd cnn_fruits_classification
```

Remplacez `<URL_DU_DEPOT>` par l’URL Git du dépôt. Le dépôt contient deux applications indépendantes à démarrer dans deux terminaux.

### 2. Installer et configurer le backend

Depuis la racine du projet :

```bash
cd BACKEND
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install tensorflow pillow
```

Sur Windows, activez l’environnement avec `.venv\Scripts\activate`.

Le modèle utilisé par l’API doit être présent ici : [BACKEND/api/model/SmoleDatasetMulticlasseFinal2.keras](BACKEND/api/model/SmoleDatasetMulticlasseFinal2.keras). Il est chargé au démarrage de Django. Une base SQLite locale est créée dans le dossier backend.

Aucun fichier [BACKEND/.env](BACKEND/.env) n’est actuellement requis par la configuration du projet. **Ne déployez pas la configuration actuelle telle quelle en production** : `DEBUG` est activé, la clé secrète est définie dans les paramètres du projet et CORS autorise toutes les origines.

### 3. Installer le frontend

Dans un second terminal, depuis la racine du projet :

```bash
cd FRONTEND
npm ci
```

L’adresse de l’API est actuellement codée dans [FRONTEND/src/api/api.js](FRONTEND/src/api/api.js) et pointe vers `http://127.0.0.1:8000/api/`. Le backend doit donc être lancé sur cette adresse pour que le frontend puisse effectuer des prédictions.

## ⚙️ Utilisation et démarrage

### Démarrer l’API Django

Dans un terminal, depuis `BACKEND/`, avec l’environnement virtuel activé :

```bash
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

L’API de prédiction est accessible à `http://127.0.0.1:8000/api/predict/`.

### Démarrer l’interface React

Dans un autre terminal, depuis `FRONTEND/` :

```bash
npm run dev
```

Ouvrez ensuite l’URL affichée par Vite, généralement `http://localhost:5173/`. Sélectionnez une image JPG, JPEG ou PNG puis lancez la prédiction. L’interface principale est disponible à `/` ; la route `/predict` existe également, mais sa page est actuellement un écran provisoire.

### Exemple d’appel direct à l’API

L’API attend une requête `multipart/form-data` avec un champ `image` :

```bash
curl -X POST http://127.0.0.1:8000/api/predict/ \
  -F "image=@/chemin/vers/votre-image.jpg"
```

Une réponse réussie contient notamment `class` et `confidence` :

```json
{
  "class": "Pomme",
  "confidence": 98.42,
  "status": "success"
}
```

Lorsque le score est inférieur à 75 %, le backend renvoie la classe `Inconnu`. Les fichiers aux extensions autres que JPG, JPEG ou PNG sont rejetés par le serializer.

## 📁 Structure du projet

```text
cnn_fruits_classification/
├── BACKEND/
│   ├── manage.py                         # Commandes d’administration Django
│   ├── requirements.txt                  # Dépendances Python déclarées
│   ├── fruits_classification_project/     # Paramètres et routes Django
│   ├── api/                              # API REST de prédiction
│   │   ├── views.py                      # Endpoint POST de prédiction
│   │   ├── serializers.py                # Validation du fichier image
│   │   ├── utils.py                      # Prétraitement et interprétation du résultat
│   │   └── model/                        # Modèle Keras utilisé par l’API
│   └── exercice2/                        # Ancien prototype de classification
└── FRONTEND/
    ├── package.json                      # Dépendances et scripts npm
    ├── vite.config.js                    # Configuration de Vite
    └── src/
        ├── api/                          # Client HTTP et appel de prédiction
        ├── components/                   # Composants réutilisables de l’interface
        ├── pages/                        # Pages React
        └── router/                       # Définition des routes
```

## 🧪 Tests et qualité du code

### Backend

Depuis `BACKEND/` :

```bash
python manage.py test
```

Le fichier de tests existe, mais ne contient actuellement aucun test applicatif. La commande vérifie donc essentiellement que le runner Django démarre correctement.

### Frontend

Depuis `FRONTEND/` :

```bash
npm run lint
npm run build
```

`lint` exécute ESLint et `build` génère la version de production dans le dossier `dist`. Pour prévisualiser cette version localement, lancez `npm run preview`.

## 🤝 Contribution

Les contributions sont les bienvenues : ouvrez une issue pour décrire un problème ou une proposition, puis soumettez une pull request avec un résumé des changements et les vérifications effectuées. Pour une modification de la classification, indiquez également les classes, données ou versions du modèle concernées.

## 📄 Licence

Aucun fichier de licence n’étant présent dans le dépôt, les conditions de réutilisation et de redistribution ne sont pas définies pour le moment. Ajoutez une licence au dépôt avant toute diffusion ou réutilisation publique.