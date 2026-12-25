# Data flows

1. The browser submits account or study actions to the Python request handler.
2. The router selects a controller. Services read and write the student's records through the database client.
3. The scheduler reads subjects, topics, tasks and sessions and writes a daily batch.
4. Analytics and risk rules summarize study records for the dashboard.
5. Calendar projections and the PDF writer return a study plan to the browser.
