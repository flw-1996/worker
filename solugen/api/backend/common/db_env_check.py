import os
import pymysql

def ensure_db_env():
    user = os.environ.get("SG_DB_USER")
    password = os.environ.get("SG_DB_PASSWORD")
    if not user or not password:
        raise SystemExit("[ERROR] SG_DB_USER and SG_DB_PASSWORD must be set.")
    try:
        host = os.environ.get("SG_DB_HOST", "127.0.0.1")
        port = int(os.environ.get("SG_DB_PORT", 3306))
        dbname = os.environ.get("SG_DB_DBNAME", "db_solugen")
        conn = pymysql.connect(host=host, port=port, user=user, password=password, database=dbname, connect_timeout=5)
        conn.close()
    except pymysql.err.OperationalError as e:
        raise SystemExit(f"[ERROR] MySQL connection failed: {e}")
