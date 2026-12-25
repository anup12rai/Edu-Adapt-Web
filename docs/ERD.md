# Database relationships

- Users have many logins, subjects, sessions, reflections and assessments.
- Subjects have many units, sessions and assessments.
- Units have many topics.
- Topics have many scheduled tasks.

Foreign keys cascade deletion through dependent records. A course code is unique per user when present. A reflection is unique per user and week. The complete column definitions are in [schema.sql](../database/schema.sql).
