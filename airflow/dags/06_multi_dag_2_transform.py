from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator
from common.sensor import transform_rows, json_to_csv

KST = pendulum.timezone("Asia/Seoul")

@dag(
    dag_id          = "06_multi_dag_2_transform",
    description     = "멀티 DAG 2 transform",
    default_args    = {
        "owner"          : "ai-cp2-11",
        "depends_on_past" : False,
        "retries"        : 1,
        "retry_delay"    : timedelta(minutes=1),
    },
    schedule        = "@once",
    start_date      = pendulum.datetime(2026, 12, 20, tz=KST),
    catchup         = False,
    tags            = ["multi-dag", "etl"]
)
def multi_dag_2_transform():
    @task(task_id="transform")
    def transform():
        context = get_current_context()
        json_path = context["dag_run"].conf["json_path"]
        print(f"DAG1의 결과물이 저장된 경로 => {json_path}")
        return json_to_csv(json_path)

    csv_path = transform()

    trigger = TriggerDagRunOperator(
        task_id                     = "trigger_load",
        trigger_dag_id              = "06_multi_dag_3_load",
        conf                        = {"csv_path": csv_path},
        trigger_run_id              = "from__{{ run_id }}",
        skip_when_already_exists    = True,
        logical_date                = None,
        fail_when_dag_is_paused     = True,
        wait_for_completion         = False
    )

    csv_path >> trigger

multi_dag_2_transform()