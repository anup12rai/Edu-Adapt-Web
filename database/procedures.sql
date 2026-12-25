-- Optional read-only procedure for inspecting subject progress in MySQL.
-- Run manually in the mysql client if needed.
DELIMITER //
CREATE PROCEDURE subject_progress(IN student_id INT)
BEGIN
    SELECT s.name, COUNT(t.id) AS total_topics, COALESCE(SUM(t.done), 0) AS completed_topics
    FROM subjects s
    LEFT JOIN units n ON n.subject_id=s.id
    LEFT JOIN topics t ON t.unit_id=n.id
    WHERE s.user_id=student_id
    GROUP BY s.id, s.name;
END//
DELIMITER ;
