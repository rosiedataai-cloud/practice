from datetime import timezone

CREATE_SENSOR_TABLE = """
CREATE TABLE IF NOT EXISTS sensor_readings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sensor_id VARCHAR(50) NOT NULL,
    timestamp DATETIME NOT NULL,
    temperature_c FLOAT NOT NULL,
    temperature_f FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_sensor_timestamp (sensor_id, timestamp)
);
"""

def extract_rows(context):
    base = context.get("logical_date") or context["dag_run"].start_date
    timestamp = base.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M-%S")
    rows = [
        {
            "sensor_id": "oven-sensor-01",
            "timestamp": timestamp,
            "temperature_c": 150.0
        },
        {
            "sensor_id": "oven-sensor-02",
            "timestamp": timestamp,
            "temperature_c": 145.0
        },
        {
            "sensor_id": "oven-sensor-03",
            "timestamp": timestamp,
            "temperature_c": 200.0
        }
    ]
    return rows

def transform_rows(rows):
    for row in rows:
        row["temperature_f"] = (row["temperature_c"] * 1.8) + 32
    return rows 

def load_rows(rows):
    from airflow.providers.mysql.hooks.mysql import MySqlHook
    sql = """
        insert into sensor_readings
            (sensor_id, timestamp, temperature_c, temperature_f)
        values
            (%s,%s,%s,%s)
        on duplicate key update temperature_c=%s, temperature_f=%s
    """
    hook = MySqlHook(mysql_conn_id="mysql_default")
    for row in rows:
        c = float(row["temperature_c"])
        f = float(row["temperature_f"])
        hook.run(sql, parameters=(row["sensor_id"], row["timestamp"], c, f, c, f))
    print(f"load 처리 완료 : {len(rows)}건 처리")

# 06 타이핑용 코드 추가

from pathlib import Path
import json
import pandas as pd

DATA_DIR = Path("/opt/airflow/data")
COLS     = ["sensor_id", "timestamp", "temperature_c", "temperature_f"]

def save_json(rows, context):
    path = DATA_DIR / context["dag"].dag_id / context["run_id"] / "sensor.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return str(path)

def json_to_csv(json_path):
    json_path = Path(json_path)
    rows = json.loads(json_path.read_text(encoding="utf-8"))
    rows = transform_rows(rows)
    csv_path = json_path.with_suffix(".csv")
    pd.DataFrame(rows, columns=COLS).to_csv(csv_path, index=False)
    return str(csv_path)

def load_csv(csv_path):
    rows = pd.read_csv(Path(csv_path)).to_dict("records")
    load_rows(rows)
    
