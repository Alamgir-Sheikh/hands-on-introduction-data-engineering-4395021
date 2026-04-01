'''DAG to create two tasks to test the Airflow environment.'''

from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': "alam",
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 0,
    'catchup': False,
    'start_date': datetime(2024, 6, 1)
}

with DAG(
    dag_id = 'two_task_dag',
    default_args=default_args,
    description = 'A two task DAG airflow',
) as dag:
    task1 = BashOperator(
        task_id='first_task',
        bash_command='echo "Starting first task" && sleep 5s && echo "First task completed"',
        dag=dag
    )

    task2 = BashOperator(
        task_id="second_task",
        bash_command='echo "Starting second task" && sleep 5s && echo "Second task completed"',
        dag=dag
    )

    task1 >> task2