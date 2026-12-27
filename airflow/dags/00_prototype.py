from airflow.sdk import dag, task
import pendulum

@dag(
    dag_id      = "prototype_dag",
    start_date  = pendulum.datetime(2026, 12, 15, tz="Asia/Seoul"),
    schedule    = "@daily",
    tags        = ["prototype", "basic"]
)
def hello_task():
    @task
    def hello():
        print("hello airflow")
    hello()

hello_task()

