# Data flow

1. A browser submits an account or study action to the request handler.
2. The router selects a controller and loads the current student's account when needed.
3. Services read or update academic records through the database client.
4. Planning and analytics calculate study blocks, progress and risk messages.
5. The response returns JSON, including a PDF download when requested.
