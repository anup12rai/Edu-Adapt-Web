from backend.config import ROOT
from backend.database.connection import Database


def initialize():
    database = Database()
    name = database.config["database"]
    schema = (ROOT / "database/schema.sql").read_text(encoding="utf-8")
    schema = schema.replace("DATABASE IF NOT EXISTS eduadapt", f"DATABASE IF NOT EXISTS `{name}`")
    schema = schema.replace("USE eduadapt;", f"USE `{name}`;")
    database.script(schema, use_database=False)
    # Upgrade the two optional subject fields used by earlier EduAdapt versions.
    for column, definition in [("credits", "INT NULL"), ("course_code", "VARCHAR(20) NULL")]:
        exists = database.script("SELECT COUNT(*) FROM information_schema.columns "
                                 f"WHERE table_schema=DATABASE() AND table_name='subjects' AND column_name='{column}';")
        if exists == "0":
            database.run(f"ALTER TABLE subjects ADD COLUMN {column} {definition}")
    print(f"Database {name} is ready.")
