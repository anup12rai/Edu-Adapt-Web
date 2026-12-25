-- Applied conditionally by run.py --init.
CREATE UNIQUE INDEX uq_subject_course ON subjects(user_id, course_code);
CREATE INDEX ix_task_date ON tasks(study_date, done);
CREATE INDEX ix_session_user_date ON sessions(user_id, studied_at);
