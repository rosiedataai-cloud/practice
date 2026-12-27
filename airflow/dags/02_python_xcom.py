from airflow.sdk import dag, task, get_current_context
import pendulum

@dag(
    dag_id      = "02_python_xcom",
    start_date  = pendulum.datetime(2026, 12, 20, tz="Asia/Seoul"),
    schedule    = None,
    catchup     = False,
    tags        = ["python", "xcom"]
)
def python_xcom():
    @task(task_id = "extract_task")
    def _extract():
        context     = get_current_context()
        run_id      = context["run_id"]
        base_date   = context.get("logical_date") or context["dag_run"].start_date
        ds          = context.get("ds") or base_date.strftime("%Y-%m-%d")
        ds_nodash   = context.get("ds_nodash") or base_date.strftime("%Y%m%d")
        return f"ds={ds}   ds_nodash={ds_nodash}   run_id={run_id}"

    @task(task_id="transform_task")
    def _transform(data):
        print(f"transform : {data}")

    data = _extract()
    _transform(data)

python_xcom()