# EduAdapt

EduAdapt is a BCA academic planning application built with HTML, CSS, JavaScript, Python and MySQL/MariaDB. It uses Python's built-in modules and XAMPP's MySQL command-line client. No pip, npm, framework or third-party library installation is required.

## Start on Windows

### 1. Start MySQL

Open **XAMPP Control Panel** and start **MySQL**. Note the port shown in XAMPP, normally 3306. Apache is optional for the first run.

### 2. Open the project

Open PowerShell in the project folder, or run

```powershell
cd "C:\Users\Acer\Desktop\eduadapt-college"
python --version
```

Python 3.10 or newer is required. If `python` is unavailable, use `py -3` in place of `python` in every command.

### 3. Check the database settings

The app reads `config.local.json` when present, otherwise `config.example.json`. Create the local file only if it does not already exist.

```powershell
if (!(Test-Path config.local.json)) { Copy-Item config.example.json config.local.json }
```

The default settings are

```json
{
  "host": "127.0.0.1",
  "port": 3306,
  "user": "root",
  "password": "",
  "database": "eduadapt"
}
```

Change the port and password to match your XAMPP MySQL installation. If XAMPP is installed elsewhere, add `"mysql_exe": "C:/your-xampp/mysql/bin/mysql.exe"` to the JSON object. Use forward slashes in that path.

### 4. Initialize and run

```powershell
python run.py --check
python run.py --init
python run.py
```

The first command checks the MySQL connection. The second creates missing tables and adds missing optional columns. Run it again after updating the project. It does not drop existing tables or accounts. The last command starts the local Python server.

Open **http://127.0.0.1:8000/** in your browser. Choose **Create account**, then log in. Use the same browser and address throughout the session. Stop the server with Ctrl+C.

If port 8000 is occupied, run `python run.py --port 8001` and open http://127.0.0.1:8001/ .

## Optional XAMPP Apache mode

Initialize MySQL first as described above. Then run

```powershell
python run.py --apache
```

This generates `gateway.cgi` and `eduadapt-apache.conf` using your current Python and project paths. Add the following line to the end of `C:/xampp/apache/conf/httpd.conf`, adjusting the path if needed.

```apache
Include "C:/Users/Acer/Desktop/eduadapt-college/eduadapt-apache.conf"
```

Restart Apache in XAMPP and open **http://localhost/eduadapt/** . Apache must have its CGI module enabled. Run `python run.py --apache` again if Python or the project moves. Use either Apache or the Python server for a browser session.

## Using EduAdapt

1. Create an account and open **Subjects**.
2. Add your own subjects, units and topics, or select **Import TU BCA Semester 4**. Reimporting skips existing course codes.
3. Set daily study minutes in **Profile**. Edit topic estimates, subject difficulty, priorities and deadlines as needed.
4. In **Planner**, generate today's blocks. The **Today** tab shows today's blocks and any unfinished earlier days; **History** lists every day, newest first. Complete all outstanding blocks before generating another batch.
5. **Calendar** shows generated and projected blocks. Download the next 7 or 30 days as a printable PDF.
6. **Focus** provides a timer and session logging. **Analytics** shows completion, focus time, risks and recommendations.
7. **Simulation** accepts a target GPA, study time and practice grade points. **Reflection** saves weekly notes.

The semester catalog contains the five taught courses and Project I. Project I uses suggested milestones. Topic durations start at 30 minutes and can be edited. GPA chances are illustrative and unvalidated. PDF output uses a built-in Latin font.

The application imports from `database/catalog.json`. The optional SQL export can be regenerated with `python database/build_catalog.py`.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| MySQL connection failed | Start MySQL, check its port in XAMPP, and update `config.local.json`. Run `python run.py --check` again. |
| MySQL client not found | Set `mysql_exe` to the full path of XAMPP's `mysql.exe`. |
| Database operation failed | Run `python run.py --init`. Check the PowerShell console for the MySQL message and confirm the configured user can create the database and tables. |
| Email or password incorrect | Use the registered email and password. Create an account if it is a new installation. |
| Login succeeds but dashboard returns to login | Use one address consistently, allow first-party cookies, and restart the current server. Avoid opening HTML files directly. |
| Apache returns 500 | Regenerate the Apache configuration, check the included path and CGI module, then inspect XAMPP's Apache error log. Try the Python server first to isolate Apache setup issues. |
| Old interface appears | Stop the old Python server, start this project from its root and refresh the browser with Ctrl+F5. |

## Tests

```powershell
python -m unittest discover -v
```

An optional end-to-end test starts its own temporary MariaDB instance on an unused local port and exercises registration, login, CGI, import, planning, PDF and profile actions. It does not use your normal XAMPP database.

```powershell
python tests/integration_mysql.py
```

The integration test expects `C:/xampp/mysql/bin`. Set `XAMPP_MYSQL_BIN` to another folder if needed. Temporary test data is removed when the test finishes.

To also test the generated XAMPP Apache CGI entry point, run

```powershell
python run.py --apache
$env:EDUADAPT_TEST_APACHE = "1"
python tests/integration_mysql.py
Remove-Item Env:EDUADAPT_TEST_APACHE
```

The optional Apache test expects `C:/xampp/apache`. Set `XAMPP_APACHE` if it is installed elsewhere.

## Project layout

- `frontend/` — static pages, CSS and JavaScript
- `backend/` — routing, controllers, services, models, algorithms and request handling
- `database/` — MySQL schema and semester catalog
- `docs/` — architecture, requirements, data flows and user manual
- `tests/` — automated checks
- `run.py` — launcher and setup commands

The previous source files are preserved in `.rewrite-backup/`. This is a code backup and does not include a database backup. The application uses the existing configured database.
