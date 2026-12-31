from backend.config import ROOT
from backend.database.connection import Database


def initialize():
    database = Database()
    name = database.config["database"]
    schema = (ROOT / "database/schema.sql").read_text(encoding="utf-8")
    schema = schema.replace("DATABASE IF NOT EXISTS eduadapt", f"DATABASE IF NOT EXISTS `{name}`")
    schema = schema.replace("USE eduadapt;", f"USE `{name}`;")
    database.script(schema, use_database=False)
    # Upgrade optional fields missing from earlier EduAdapt versions.
    for table, column, definition in [("subjects", "credits", "INT NULL"),
                                      ("subjects", "course_code", "VARCHAR(20) NULL"),
                                      ("users", "avatar", "MEDIUMTEXT NULL"),
                                      ("tasks", "completed_on", "DATE NULL")]:
        exists = database.script("SELECT COUNT(*) FROM information_schema.columns "
                                 f"WHERE table_schema=DATABASE() AND table_name='{table}' AND column_name='{column}';")
        if exists == "0":
            database.run(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")
    # Reflections used to be saved under Monday; weeks now start on the Sunday before.
    # A note is left as it is if that Sunday already has one.
    database.run("UPDATE IGNORE reflections SET week_start=DATE_SUB(week_start,INTERVAL 1 DAY) WHERE WEEKDAY(week_start)=0")
    print(f"Database {name} is ready.")
