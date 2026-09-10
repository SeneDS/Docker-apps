# Configuration Airflow avec Docker 📦

Ce dépôt contient une configuration **Docker Compose conviviale pour les développeurs**
pour Apache Airflow avec l'exécuteur Celery, un broker Redis et une base de données
PostgreSQL. Il est destiné uniquement au développement local et aux essais.

## 📁 Structure du projet

```
├── docker-compose.yaml      # fichier compose principal
├── .env                     # variables d'environnement (non commitées !)
├── dags/                    # définitions de vos DAGs
├── logs/                    # journaux Airflow (montage)
├── plugins/                 # plugins personnalisés
└── README.md                # ce document
```

> **Remarque :** pour un déploiement en production, utilisez une orchestration
> plus robuste et ne lancez jamais Airflow avec des mots de passe par défaut ou
> des ports ouverts.

## 🚀 Pour commencer

1. **Copiez le fichier d'environnement exemple**
   ```sh
   cp .env .env.local
   # modifiez les identifiants, les tags d'image, etc.
   ```

2. **Modifiez les variables si nécessaire**
   La plupart des valeurs de configuration (nom de l'image, UID, identifiants de
   base de données, nom d'utilisateur/mot de passe de l'interface web,
   dépendances Python supplémentaires) se trouvent dans le fichier `.env`. Ces
   valeurs sont injectées dans les services par `docker-compose` et sont
   extraites du `docker-compose.yaml` principal pour des raisons de clarté et de
   sécurité.

3. **Démarrez la stack**
   ```sh
   docker compose up -d
   ```
   L'interface web est accessible à `http://localhost:8080`.

4. **Tâches courantes**
   - Reconstruire les images : `docker compose build`
   - Lancer le conteneur CLI : `docker compose run --rm airflow-cli airflow info`

5. **Nettoyage**
   ```sh
   docker compose down --volumes
   ```

## 📌 Conseils pour un rendu professionnel

- **Ne stockez pas de secrets dans Git.** Ajoutez `.env` (et variantes) à
  `.gitignore` ou utilisez des fichiers gérés par votre pipeline CI/CD (`.env.dev`,
  `.env.prod`, etc.).
- **Documentez les modifications.** Si de nouvelles variables sont nécessaires,
  décrivez-les en tête du fichier `.env`.
- **Séparez vos fichiers compose** pour des surcharges de production : utilisez
  `docker-compose.override.yaml` ou `docker-compose.prod.yml`.
- **Organisez vos DAGs et plugins** dans leurs dossiers respectifs et évitez de
  gonfler le dépôt avec des binaires volumineux.

Bonne configuration Airflow ! 




image de reserve: apache/airflow:3.0.2☁️🛠️
