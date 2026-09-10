# Spark Docker Compose Cluster 📦

Ce dossier contient une configuration Docker Compose pour lancer un 
cluster Apache Spark simple (master + worker) afin de développer et 
tester des applications Spark localement.

---

## 🔧 Prérequis
- Docker & Docker Compose installés sur votre machine
- (Optionnel) Visual Studio Code avec Python/Scala & Jupyter extensions

---

## 🚀 Démarrage du cluster

```bash
# se placer dans le dossier racine du projet
cd /Users/etiennesene/Desktop/Docker-apps/spark

# (facultatif) supprimer d'anciens conteneurs/réseaux
docker-compose down --remove-orphans
docker network prune -f

# démarrer les services en arrière-plan
docker-compose up -d
```

Deux conteneurs sont créés :

- `spark-master` écoute sur `localhost:7077` (Master URI) et l'UI sur `8085`
- `spark-worker` rejoint automatiquement le master

Vous pouvez vérifier qu'ils tournent :

```bash
docker ps | grep spark-master
```

---

## 🧪 Exécuter des applications Spark

Le conteneur ne contient pas votre code, il expose juste un master.
Vous pouvez lancer vos jobs depuis l'hôte (VS Code ou terminal) :

### Python (PySpark)

1. Créez un environnement virtuel et installez PySpark :
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install pyspark==3.5.0
   ```
2. Exemple de script `app.py` :
   ```python
   from pyspark.sql import SparkSession

   spark = (
       SparkSession.builder
           .appName("test-vscode")
           .master("spark://localhost:7077")
           .getOrCreate()
   )

   df = spark.range(10)
   df.show()
   spark.stop()
   ```
3. Exécutez-le :
   ```bash
   spark-submit --master spark://localhost:7077 app.py
   # ou python app.py
   ```

### Scala/Java

Utilisez `spark-shell` ou `spark-submit` en pointant vers le master :

```bash
spark-shell --master spark://localhost:7077
``` 

Vous pouvez aussi développer avec Metals dans VS Code.

---

## 🐳 Utiliser un client conteneurisé

Pour éviter toute configuration Java/Hadoop locale, un service "client" est
fourni dans `docker-compose.yaml`. Il monte votre répertoire `spark-apps` et
se connecte automatiquement au réseau du cluster.

Vous pouvez ouvrir un shell interactif dedans :

```bash
docker-compose run --rm client bash
# puis, à l'invite du conteneur :
/opt/spark/bin/spark-shell --master spark://spark-master:7077
# ou
/opt/spark/bin/pyspark --master spark://spark-master:7077
```

Cela garantit que toutes les commandes Spark tournent dans l'environnement
Linux pré-configuré et évite les erreurs de JVM sur macOS.


---

## 📡 Interface Web

Ouvrez [http://localhost:8085](http://localhost:8085) pour accéder à 
l'interface du master : voyez les applications, executors, journaux, etc.

---

## 🛠 Nettoyage et arrêt

```bash
docker-compose down --remove-orphans
```

Pour récupérer de l'espace, supprimez les réseaux et volumes :
`docker network prune -f` et `docker volume prune -f`.

---

## 📝 Notes

- l'image utilisée est `apache/spark:3.5.0`; les variables d'environnement
  Bitnami (SPARK_MODE, etc.) ne s'appliquent pas.
- les commandes `command:` sont définies dans `docker-compose.yaml`
  pour lancer explicitement le master et le worker.
- Ce README est un point de départ ; adaptez-le pour votre projet Spark.

---

Bonne exploration de Spark ! 🔥
