from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from common.sensor import CREATE_SENSOR_TABLE, load_csv

KST = pendulum.timezone("Asia/Seoul")

@dag(
    dag_id          = "06_multi_dag_3_load",
    description     = "멀티 DAG 3 load",
    default_args    = {
        "owner"             : "ai-cp2-11",
        "depends_on_past"   : False,
        "retries"           : 1,
        "retry_delay"       :timedelta(minutes=1),
    },
    schedule        = "@once",
    start_date      = pendulum.datetime(2026, 12, 20, tz=KST),
    catchup         = False,
    tags            = ["multi-dag", "etl"]
)
def multi_dag_3_load():
    create_table    = SQLExecuteQueryOperator(
        task_id     = "create_table_task",
        conn_id     = "mysql_default",
        sql         = CREATE_SENSOR_TABLE 
    )

    @task(task_id="load")
    def load():
        context = get_current_context()
        csv_path = context["dag_run"].conf["csv_path"]
        load_csv(csv_path)

    create_table >> load()

multi_dag_3_load()