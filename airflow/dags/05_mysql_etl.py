from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from common.sensor import CREATE_SENSOR_TABLE, extract_rows, transform_rows, load_rows

KST = pendulum.timezone("Asia/Seoul")

@dag(
    dag_id          = "05_mysql_etl",
    description     = "mysql 대상으로 한 ETL",
    default_args    = {
        "owner"             : "ai-cp2-11",
        "depends_on_past"   : False,
        "retries"           : 1,
        "retry_delay"       : timedelta(minutes=1),
    },
    schedule        = "@once",
    start_date      = pendulum.datetime(2026, 12, 20, tz=KST),
    catchup         = False,
    tags            = ["mysql", "etl"]
)
def mysql_etl():
    create_table = SQLExecuteQueryOperator(
        task_id = "create_table_task",
        conn_id = "mysql_default",
        sql     = CREATE_SENSOR_TABLE
    )

    @task(task_id="extract")
    def extract():
        return extract_rows(get_current_context())

    @task(task_id="transform")
    def transform(rows):
        return transform_rows(rows)

    @task(task_id="load")
    def load(rows):
        load_rows(rows)

    raw = extract()
    processed = transform(raw)
    load(processed)

    create_table >> raw

mysql_etl()