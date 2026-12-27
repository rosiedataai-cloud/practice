from airflow.sdk import dag, task
from airflow.providers.standard.operators.empty import EmptyOperator
import pendulum
import random

@dag(
    dag_id      = "04_basic_branching",
    start_date  = pendulum.datetime(2026, 12, 20, tz="Asia/Seoul"),
    schedule    = None,
    catchup     = False,
    tags        = ["branch", "basic"]
)
def basic_branching():
    @task.branch(task_id="branch")
    def choice_branch():
        selected = random.choice(["process", "skip"])
        return selected

    @task(task_id="process")
    def run_process():
        print("process task 수행")

    start   = EmptyOperator(task_id="start")
    skip    = EmptyOperator(task_id="skip")
    end     = EmptyOperator(task_id="end", 
                            trigger_rule="none_failed_min_one_success")
    branch  = choice_branch()
    process = run_process()

    start >> branch
    branch >> [process, skip] >> end

basic_branching()