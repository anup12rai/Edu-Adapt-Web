from backend.config import ROOT
from backend.database.connection import execute


def initialize():
    execute((ROOT / "database/schema.sql").read_text(encoding="utf-8"), use_database=False)
    execute((ROOT / "database/tu_bca_syllabus.sql").read_text(encoding="utf-8"))
    # Existing installations from the first version may lack these columns.
    for name, definition in [("credits", "INT NULL"), ("course_code", "VARCHAR(20) NULL")]:
        found = execute("SELECT COUNT(*) FROM information_schema.columns "
                        f"WHERE table_schema=DATABASE() AND table_name='subjects' AND column_name='{name}'")
        if found == "0":
            execute(f"ALTER TABLE subjects ADD COLUMN {name} {definition}")
    indexes = [("subjects", "uq_subject_course", "UNIQUE", "user_id,course_code"),
               ("tasks", "ix_task_date", "", "study_date,done"),
               ("sessions", "ix_session_user_date", "", "user_id,studied_at")]
    for table, name, kind, columns in indexes:
        found = execute("SELECT COUNT(*) FROM information_schema.statistics "
                        f"WHERE table_schema=DATABASE() AND table_name='{table}' AND index_name='{name}'")
        if found == "0":
            execute(f"CREATE {kind} INDEX {name} ON {table}({columns})")
    print("EduAdapt database is ready.")
