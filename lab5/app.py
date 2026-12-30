import os
import socket
import subprocess
from flask import Flask, jsonify
import pymysql
import psycopg

app = Flask(__name__)

def get_ipv4_addresses():
    addrs = []
    try:
        out = subprocess.check_output(["hostname", "-I"], text=True, timeout=2)
        for token in out.split():
            if "." in token and not token.startswith("127."):
                addrs.append(token)
    except Exception:
        pass
    if not addrs:
        try:
            info = socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET)
            addrs = sorted({item[4][0] for item in info if not item[4][0].startswith("127.")})
        except Exception:
            addrs = []
    return addrs

def fetch_records(driver, host, port, name, user, password):
    if driver == "mysql":
        conn = pymysql.connect(
            host=host,
            port=int(port),
            user=user,
            password=password,
            database=name,
            charset="utf8mb4",
            connect_timeout=4,
            read_timeout=4,
            write_timeout=4,
        )
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT id, full_name, group_code FROM student_record ORDER BY id")
                rows = cur.fetchall()
            return [{"id": r[0], "full_name": r[1], "group_code": r[2]} for r in rows]
        finally:
            conn.close()
    elif driver == "postgres":
        conn = psycopg.connect(
            host=host,
            port=int(port),
            dbname=name,
            user=user,
            password=password,
            connect_timeout=4,
            options="-c statement_timeout=4000",
        )
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT id, full_name, group_code FROM student_record ORDER BY id")
                rows = cur.fetchall()
            return [{"id": r[0], "full_name": r[1], "group_code": r[2]} for r in rows]
        finally:
            conn.close()
    raise ValueError(f"Unsupported DB_DRIVER: {driver}")

@app.route("/")
def index():
    driver = os.environ.get("DB_DRIVER", "").strip().lower()
    host = os.environ.get("DB_HOST", "").strip()
    port = os.environ.get("DB_PORT", "").strip()
    name = os.environ.get("DB_NAME", "").strip()
    user = os.environ.get("DB_USER", "").strip()
    password = os.environ.get("DB_PASSWORD", "")
    hostname = socket.gethostname()
    ipv4 = get_ipv4_addresses()

    payload = {
        "student": {"full_name": "Каміла", "group_code": "6.F2.25-pi-c2"},
        "container": {"hostname": hostname, "ipv4": ipv4},
        "db": {"driver": driver, "host": host, "port": port, "name": name, "user": user},
        "records": None,
        "error": None,
    }
    try:
        payload["records"] = fetch_records(driver, host, port, name, user, password)
        status = 200
    except Exception as exc:
        payload["error"] = str(exc)
        status = 503

    html_rows = "".join(
        f"<tr><td>{r['id']}</td><td>{r['full_name']}</td><td>{r['group_code']}</td></tr>"
        for r in (payload["records"] or [])
    )
    status_block = (
        f"<table border='1' cellpadding='6'><tr><th>id</th><th>full_name</th><th>group_code</th></tr>{html_rows}</table>"
        if payload["records"] is not None
        else f"<p style='color:#b00020'><b>Помилка підключення:</b> {payload['error']}</p>"
    )
    html = f"""<!doctype html>
<html lang="uk">
<head><meta charset="utf-8"><title>Lab 5</title></head>
<body>
  <h2>Лабораторна робота 5 — Docker Networking</h2>
  <p><b>Студент:</b> {payload['student']['full_name']} ({payload['student']['group_code']})</p>
  <p><b>Hostname контейнера:</b> {hostname}</p>
  <p><b>IPv4-адреси:</b> {', '.join(ipv4) if ipv4 else 'не визначено'}</p>
  <p><b>СКБД:</b> {driver} | <b>Адреса:</b> {host}:{port} | <b>БД:</b> {name}</p>
  {status_block}
</body>
</html>"""
    return html, status

@app.route("/health.json")
def health():
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

