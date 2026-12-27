-- Optional indexes for a fresh installation. Check for existing indexes before running.
CREATE INDEX ix_eduadapt_tasks_date ON tasks(study_date, done);
CREATE INDEX ix_eduadapt_sessions_date ON sessions(user_id, studied_at);
