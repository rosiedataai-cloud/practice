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
    
