"""Optional isolated XAMPP/MariaDB integration test. Run from the project root."""
import base64
import http.cookiejar
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

ROOT = Path(__file__).resolve().parent.parent
BIN = Path(os.environ.get("XAMPP_MYSQL_BIN", "C:/xampp/mysql/bin"))
FLAGS = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0


def main():
    if not (BIN / "mysqld.exe").exists():
        raise SystemExit("Set XAMPP_MYSQL_BIN to XAMPP's mysql/bin directory.")
    scratch = ROOT / ".local-test"
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as directory:
        temp = Path(directory)
        data = temp / "data"
        subprocess.run([str(BIN / "mysql_install_db.exe"), f"--datadir={data}", "--skip-networking"],
                       check=True, creationflags=FLAGS, stdout=subprocess.DEVNULL)
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        config = temp / "config.json"
        config.write_text(json.dumps({"host":"127.0.0.1", "port":port, "user":"root", "password":"",
                                      "database":"eduadapt_test", "mysql_exe":str(BIN / "mysql.exe")}), encoding="utf-8")
        os.environ["EDUADAPT_CONFIG"] = str(config)
        with (temp / "mysql.log").open("wb") as log:
            process = subprocess.Popen([str(BIN / "mysqld.exe"), "--no-defaults", f"--basedir={BIN.parent}",
                                        f"--datadir={data}", f"--port={port}", "--bind-address=127.0.0.1", "--console"],
                                       stdout=log, stderr=log, creationflags=FLAGS)
            server = None
            try:
                for _ in range(60):
                    check = subprocess.run([str(BIN / "mysql.exe"), "--protocol=TCP", "-h", "127.0.0.1",
                                            "-P", str(port), "-u", "root", "-e", "SELECT 1"],
                                           capture_output=True, creationflags=FLAGS)
                    if check.returncode == 0:
                        break
                    if process.poll() is not None:
                        raise RuntimeError("Isolated MariaDB failed to start.")
                    time.sleep(.25)
                else:
                    raise RuntimeError("Timed out starting isolated MariaDB.")
                sys.path.insert(0, str(ROOT))
                from backend.database.setup import initialize
                from backend.server import Handler
                initialize()
                server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
                threading.Thread(target=server.serve_forever, daemon=True).start()
                url = f"http://127.0.0.1:{server.server_port}/api.cgi"
                opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))

                def call(action, data=None, expected=200):
                    request = urllib.request.Request(url, data=json.dumps({"action":action, "data":data or {}}).encode(),
                                                     headers={"Content-Type":"application/json"})
                    try:
                        response = opener.open(request, timeout=60)
                    except urllib.error.HTTPError as exc:
                        response = exc
                    payload = json.loads(response.read())
                    assert response.status == expected, (action, response.status, payload)
                    return payload

                call("dashboard", expected=401)
                call("register", {"name":"Test Student","email":"student@example.test","password":"test-password"})
                assert call("dashboard")["user"]["name"] == "Test Student"
                call("logout")
                call("login", {"email":"student@example.test","password":"incorrect"}, expected=401)
                call("login", {"email":"student@example.test","password":"test-password"})
                if os.environ.get("EDUADAPT_TEST_APACHE") == "1":
                    from apache_smoke import check_apache
                    check_apache(ROOT, temp, config, FLAGS)
                # Exercise the same CGI entry point used by XAMPP Apache.
                def cgi(action, values, cookie=""):
                    body = json.dumps({"action":action, "data":values}).encode("utf-8")
                    env = os.environ.copy()
                    env.update(REQUEST_METHOD="POST", CONTENT_LENGTH=str(len(body)), HTTP_COOKIE=cookie)
                    output = subprocess.run([sys.executable, str(ROOT / "gateway.cgi")], input=body,
                                            capture_output=True, env=env, check=True).stdout
                    headers, payload = output.split(b"\r\n\r\n", 1)
                    assert b"Status: 200" in headers, (headers, payload)
                    return headers, json.loads(payload)

                headers, _ = cgi("login", {"email":"student@example.test","password":"test-password"})
                cookie = next(line.split(b": ", 1)[1].split(b";", 1)[0].decode()
                              for line in headers.split(b"\r\n") if line.startswith(b"Set-Cookie:"))
                assert cgi("dashboard", {}, cookie)[1]["user"]["name"] == "Test Student"
                call("import")
                data = call("dashboard")
                assert len(data["subjects"]) == 6 and len(data["topics"]) > 40
                call("import")
                assert len(call("dashboard")["subjects"]) == 6
                call("generate")
                data = call("dashboard")
                call("generate", expected=400)
                # Plan the blocks for yesterday and finish them today, one by one and through the topic.
                import datetime as dt
                from backend.database.connection import Database
                today, yesterday = dt.date.today().isoformat(), (dt.date.today() - dt.timedelta(days=1)).isoformat()
                Database().run("UPDATE tasks SET study_date=?", (yesterday,))
                assert all(task["completed_on"] is None for task in call("dashboard")["tasks"])
                call("topic_toggle", {"id":data["tasks"][0]["topic_id"], "done":1})
                for task in data["tasks"]:
                    call("task_done", {"id":task["id"]})
                assert all(task["done"] and task["date"] == yesterday and task["completed_on"] == today
                           for task in call("dashboard")["tasks"])
                # Databases from earlier versions gain the column and keep their finished tasks.
                Database().run("ALTER TABLE tasks DROP COLUMN completed_on")
                initialize()
                assert all(task["done"] and task["completed_on"] is None for task in call("dashboard")["tasks"])
                call("generate")
                assert call("calendar", {"days":7})["events"]
                assert call("pdf", {"days":30})["pdf"]
                call("assessment", {"subject_id":data["subjects"][0]["id"],"grade":3.7})
                assert call("simulate", {"minutes":120,"days":7,"gpa":3.8})["available"]
                call("reflection", {"note":"Integration test"})
                # A note saved under Monday by an earlier version moves to the Sunday before.
                week = call("dashboard")["week"]
                assert dt.date.fromisoformat(week).weekday() == 6
                Database().run("UPDATE reflections SET week_start=DATE_ADD(week_start,INTERVAL 1 DAY)")
                for _ in range(2):
                    initialize()
                    assert call("dashboard")["reflections"] == [{"week":week, "note":"Integration test"}]
                call("profile", {"name":"Updated Student","daily_minutes":90})
                assert call("dashboard")["user"]["avatar"] is None
                photo = "data:image/jpeg;base64," + base64.b64encode(b"\xff\xd8\xff" + bytes(44000)).decode()
                for avatar in ("icon:thor", photo):
                    call("avatar", {"avatar":avatar})
                    assert call("dashboard")["user"]["avatar"] == avatar
                call("avatar", {"avatar":"icon:unknown"}, expected=400)
                call("avatar", {"avatar":None})
                assert call("dashboard")["user"]["avatar"] is None
                call("delete_account", {"password":"test-password"})
                call("dashboard", expected=401)
                print("MySQL integration: registration, login, import, planning, PDF, simulation and profile passed.")
            finally:
                if server:
                    server.shutdown()
                    server.server_close()
                subprocess.run([str(BIN / "mysqladmin.exe"), "--protocol=TCP", "-h", "127.0.0.1",
                                "-P", str(port), "-u", "root", "shutdown"], capture_output=True, creationflags=FLAGS)
                if process.poll() is None:
                    process.terminate()
                process.wait(timeout=15)


if __name__ == "__main__":
    main()
