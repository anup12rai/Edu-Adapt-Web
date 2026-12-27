"""MySQL access through the XAMPP client. No Python database package is needed."""
import json
import os
import re
import subprocess
from pathlib import Path
from backend.config import settings
from backend.database.query import bind


class DatabaseError(RuntimeError):
    pass


class Database:
    def __init__(self):
        self.config = settings()

    def script(self, statement, use_database=True):
        cfg = self.config
        candidates = [cfg.get("mysql_exe"), r"C:\xampp\mysql\bin\mysql.exe", "mysql"]
        executable = next((str(p) for p in candidates if p and (p == "mysql" or Path(p).is_file())), "mysql")
        args = [executable, "--protocol=TCP", "--connect-timeout=5", "--batch", "--raw",
                "--skip-column-names", "--default-character-set=utf8mb4",
                "-h", cfg["host"], "-P", str(cfg["port"]), "-u", cfg["user"]]
        if use_database:
            args.append(cfg["database"])
        env = os.environ.copy()
        env["MYSQL_PWD"] = cfg["password"]
        try:
            sql = (
                "SET NAMES utf8mb4 COLLATE utf8mb4_unicode_ci;\n"
                "SET SESSION collation_connection = 'utf8mb4_unicode_ci';\n"
                + statement
            )

            result = subprocess.run(
                args,
                input=sql,
                text=True,
                encoding="utf-8",
                capture_output=True,
                env=env,
                timeout=45
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise DatabaseError("MySQL client could not run. Check XAMPP and config.local.json.") from exc
        if result.returncode:
            # Keep diagnostics on the server console, away from HTTP/CGI output.
            import sys
            print(result.stderr.strip(), file=sys.stderr)
            raise DatabaseError("MySQL operation failed. Check XAMPP, database setup and the server console.")
        return result.stdout.strip()

    def all(self, statement, values=(), columns=()):
        if not columns:
            raise ValueError("A column list is required.")
        fields = ",".join(f"'{c}',q.`{c}`" for c in columns)
        query = f"SELECT JSON_OBJECT({fields}) FROM ({bind(statement, values)}) AS q;"
        output = self.script(query)
        return [json.loads(line) for line in output.splitlines()] if output else []

    def one(self, statement, values=(), columns=()):
        rows = self.all(statement, values, columns)
        return rows[0] if rows else None

    def run(self, statement, values=()):
        self.script(bind(statement, values) + ";")

    def insert(self, statement, values=()):
        return int(self.script(bind(statement, values) + "; SELECT LAST_INSERT_ID();"))


db = Database
