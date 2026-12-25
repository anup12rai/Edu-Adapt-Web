# Architecture

The presentation layer consists of static HTML pages, CSS and JavaScript under `frontend`.

The application layer under `backend` routes requests to controllers and services. Models read and write database records. Algorithms calculate priorities, risks, recommendations and estimates.

The data layer uses MySQL-compatible SQL in `database`. Python invokes the XAMPP MySQL client. Apache can run the CGI entry point, or the built-in Python HTTP server can serve the same application locally.
