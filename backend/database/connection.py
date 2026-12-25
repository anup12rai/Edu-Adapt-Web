
import os
from pathlib import Path
import subprocess
from backend.config import config


def execute(statement, use_database=True):
    cfg = config()

    exe = next(
        (
            p for p in (
                cfg.get("mysql_exe", ""),
                r"C:\xampp\mysql\bin\mysql.exe",
                "mysql"
            )
            if p and (p == "mysql" or Path(p).is_file())
        ),
        "mysql"
    )

    env = os.environ.copy()
    env["MYSQL_PWD"] = cfg["password"]

    args = [
        exe,
        "--connect-timeout=5",
        "--batch",
        "--raw",
        "--skip-column-names",
        "--default-character-set=utf8mb4",
        "-h", cfg["host"],
        "-P", str(cfg["port"]),
        "-u", cfg["user"]
    ]

    if use_database:
        args.append(cfg["database"])

    result = subprocess.run(
        args,
        input=statement,
        text=True,
        encoding="utf-8",
        capture_output=True,
        env=env
    )

    if result.returncode:
        print("MYSQL EXECUTABLE:", exe)
        print("MYSQL ERROR:", result.stderr)
        print("MYSQL OUTPUT:", result.stdout)
        raise RuntimeError("Database operation failed.")

    return result.stdout.strip()
