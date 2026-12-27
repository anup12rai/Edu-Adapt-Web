# Architecture

The browser loads static HTML, CSS and JavaScript from the Python HTTP server or XAMPP Apache. Browser requests go to `api.cgi` as JSON. The request handler reads the session cookie and calls the explicit router. Controllers invoke services, which use models and the MySQL command-line client.

The planning algorithms work with subject, topic, task and session records. Calendar projections and PDF generation use the same scheduling rules.
