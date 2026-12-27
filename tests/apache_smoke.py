"""Optional XAMPP Apache check, called by integration_mysql.py when enabled."""
import http.cookiejar
import json
import os
from pathlib import Path
import socket
import subprocess
import time
import urllib.request


def check_apache(root, temp, config, flags):
    apache = Path(os.environ.get("XAMPP_APACHE", "C:/xampp/apache"))
    executable = apache / "bin/httpd.exe"
    include = root / "eduadapt-apache.conf"
    if not executable.exists() or not include.exists():
        raise RuntimeError("Install XAMPP Apache and run python run.py --apache first.")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    conf = temp / "httpd-test.conf"
    modules = ["authz_core", "alias", "dir", "mime", "env", "cgi"]
    loads = "\n".join(f"LoadModule {name}_module modules/mod_{name}.so" for name in modules)
    conf.write_text(f'''ServerRoot "{apache.as_posix()}"
Listen 127.0.0.1:{port}
ServerName 127.0.0.1
PidFile "{(temp / 'httpd.pid').as_posix()}"
ErrorLog "{(temp / 'apache-error.log').as_posix()}"
{loads}
TypesConfig conf/mime.types
SetEnv EDUADAPT_CONFIG "{config.as_posix()}"
Include "{include.as_posix()}"
''', encoding="utf-8")
    with (temp / "apache-console.log").open("wb") as log:
        process = subprocess.Popen([str(executable), "-X", "-f", str(conf)], stdout=log, stderr=log, creationflags=flags)
        try:
            url = f"http://127.0.0.1:{port}/eduadapt/"
            for _ in range(80):
                try:
                    with urllib.request.urlopen(url, timeout=1) as response:
                        assert response.status == 200
                    break
                except OSError:
                    if process.poll() is not None:
                        raise RuntimeError("Apache exited: " + (temp / "apache-console.log").read_text(errors="replace"))
                    time.sleep(.25)
            else:
                raise RuntimeError("Apache did not start.")
            opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
            for action, data in [("login", {"email":"student@example.test","password":"test-password"}), ("dashboard", {})]:
                req = urllib.request.Request(url + "api.cgi", data=json.dumps({"action":action,"data":data}).encode(),
                                             headers={"Content-Type":"application/json"})
                with opener.open(req, timeout=30) as response:
                    payload = json.loads(response.read())
                if action == "dashboard":
                    assert payload["user"]["name"] == "Test Student"
            print("XAMPP Apache CGI login and dashboard passed.")
        finally:
            process.terminate()
            process.wait(timeout=15)
