from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator
from common.sensor import extract_rows, save_json

KST = pendulum.timezone("Asia/Seoul")

@dag(
    dag_id              = "06_multi_dag_1_extract",
    description         = " mysql 대상으로 한 ETL",
    default_args        = {
        "owner"             : "ai-cp2-11",
        "depends_on_past"   : False,
        "retries"           : 1,
        "retry_delay"       : timedelta(minutes=1),
    },
    schedule    = "@once",
    start_date  = pendulum.datetime(2026, 12, 20, tz=KST),
    catchup     = False,
    tags        = ["multi-dag", "etl"]
)
def multi_dag_1_extract():
    @task(task_id="extract")
    def extract():
        c = get_current_context()
        rows = extract_rows(c)
        path = save_json(rows, c)
        return path

    json_path = extract()

    trigger = TriggerDagRunOperator(
        task_id                     = "trigger_transform",
        trigger_dag_id              = "06_multi_dag_2_transform",
        conf                        = {"json_path": json_path},
        trigger_run_id              = "from__{{ run_id }}",
        skip_when_already_exists    = True,
        logical_date                = None,
        fail_when_dag_is_paused     = True,
        wait_for_completion         = False                 
    )

    json_path >> trigger

multi_dag_1_extract()