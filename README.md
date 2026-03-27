# Music Data Pipeline - Simulation de Plateforme de Streaming

Projet academique - Ecole IPSI (Master Data Engineering)

## Presentation

Ce projet simule une plateforme de streaming musical inspiree d'Apple Music ou Spotify, avec un pipeline Big Data complet.

Objectif: reproduire une architecture realiste de traitement de donnees, depuis la generation d'evenements jusqu'a leur ingestion, stockage distribue, traitement analytique et visualisation.

## Objectifs

- Simuler des evenements d'ecoute musicale en temps reel
- Construire un pipeline de donnees complet (streaming + batch)
- Stocker les donnees dans un systeme distribue (HDFS)
- Orchestrer les traitements avec Airflow
- Exposer les donnees via un dashboard

## Architecture

### Pipeline actuel (fonctionnel)

Generation -> Kafka -> HDFS -> Analyse -> Dashboard

### Pipeline cible (evolution)

Generation -> Airflow -> HDFS -> Traitement -> Analyse

## Technologies utilisees

- Python
- Apache Kafka
- Apache Airflow
- Hadoop / HDFS
- Hive
- Spark
- Flask
- Docker / Docker Compose
- Faker
- Pandas

## Composants principaux

- Producer: genere des evenements d'ecoute realistes
- Kafka: transporte les donnees en streaming
- Airflow: orchestre les workflows (DAGs)
- HDFS: stockage distribue des donnees
- Python: traitement, transformation et analyse
- Flask: interface de visualisation (dashboard)

## Structure du projet

```text
music-data-pipeline/
├── airflow/               # Configuration Airflow
├── config/                # Configuration Hadoop / HDFS / Hive
├── dags/                  # DAGs Airflow
├── data/                  # Donnees generees
├── scripts/               # Scripts d'execution
├── music-faker/           # Pipeline principal operationnel
├── music/                 # Structure cible modulaire
├── music_csv/             # Prototype base sur CSV
├── docker-compose.yml     # Infrastructure
└── README.md
```

Note importante: le dossier `music-faker` contient l'implementation principale fonctionnelle.

## Fonctionnement du pipeline

### 1. Generation des donnees

Simulation de donnees realistes:

- utilisateurs
- musiques
- evenements d'ecoute

### 2. Ingestion (Kafka)

- transmission des evenements en temps reel
- gestion du flux de donnees

### 3. Stockage (HDFS)

- stockage distribue
- partitionnement des donnees

### 4. Traitement

- validation
- transformation
- agregation

### 5. Visualisation

- dashboard Flask
- suivi des metriques

## Cas d'usage

- Analyse des tendances musicales
- Recommandation de contenus
- Analyse du comportement utilisateur
- Simulation de systemes Big Data reels

## Competences demontrees

- Data Engineering
- Big Data Architecture
- Streaming de donnees
- Orchestration (Airflow)
- Traitement distribue

## Installation

### Prerequis

- Python 3.9+
- Docker / Docker Compose

### Installation des dependances

```bash
pip install -r music-faker/requirements.txt
```

### Lancer les services

```bash
python scripts/start_services.py
```

### Lancer le pipeline

```bash
python scripts/start_pipeline.py
```

### Acces

- Dashboard: http://localhost:5001
- HDFS UI: http://localhost:9871

## Remarques

Le projet a ete nettoye et restructure de maniere progressive pour:

- ameliorer la lisibilite
- conserver une version fonctionnelle stable
- preparer une evolution vers une architecture plus industrielle

## Ameliorations futures

1. Integration complete avec Airflow
2. Consolidation des modules
3. Ajout de tests automatises
4. Optimisation des pipelines
5. Ajout d'un schema d'architecture et d'une capture du dashboard dans ce README

## Contribution

Projet academique realise en groupe.

Refactorisation, structuration, documentation et mise en production GitHub: Said Mekaouar.

## Contact

LinkedIn: https://www.linkedin.com/in/TON-LINKEDIN
