-- Optional inspection query for MySQL or MariaDB.
SELECT s.id, s.name, COUNT(t.id) AS topics, COALESCE(SUM(t.done), 0) AS completed
FROM subjects s
LEFT JOIN units n ON n.subject_id=s.id
LEFT JOIN topics t ON t.unit_id=n.id
GROUP BY s.id, s.name;
