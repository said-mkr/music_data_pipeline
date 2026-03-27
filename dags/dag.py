from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

# Définition du DAG
with DAG(
    dag_id="music_data_pipeline_demo",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",  # Exécution quotidienne
    catchup=False,  # Pas de rattrapage des dates passées
    tags=["demo", "music-data-pipeline"],
    description="DAG de démonstration pour le projet music-data-pipeline"
) as dag:

    # Tâche 1 : afficher la date
    afficher_date = BashOperator(
        task_id="log_execution_date",
        bash_command="date"
    )

    # Tâche 2 : afficher un message
    dire_bonjour = BashOperator(
        task_id="log_pipeline_message",
        bash_command="echo 'music-data-pipeline: DAG Airflow opérationnel'"
    )

    # Définir l'ordre d'exécution
    afficher_date >> dire_bonjour
