# Database relationships

Users have many logins, subjects, sessions, assessments and reflections. Subjects contain units, units contain topics, and topics have scheduled tasks. Sessions and assessments also reference a subject. The schema defines foreign keys and cascading deletion of dependent records.

See [schema.sql](../database/schema.sql) for columns and relationships.
