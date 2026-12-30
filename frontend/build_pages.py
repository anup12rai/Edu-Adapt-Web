"""Regenerate the static page shells after changing the shared script list."""
from pathlib import Path

root = Path(__file__).resolve().parent
scripts = ["api", "utils", "avatars", "auth", "dashboard", "subjects", "planner", "calendar",
           "analytics", "pomodoro", "simulation", "reflection", "profile", "notifications", "main"]
tags = "".join(f'<script defer src="js/{name}.js"></script>' for name in scripts)
for page in ["index", "login", "register", "dashboard", "subjects", "planner", "calendar",
             "analytics", "focus", "simulation", "reflection", "profile"]:
    html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>EduAdapt · {page.title()}</title>
  <script src="js/theme.js"></script>
  <link rel="stylesheet" href="css/main.css">
  {tags}
</head>
<body>
  <div id="app"></div>
  <dialog id="dialog"></dialog>
  <div id="toast" role="status" aria-live="polite"></div>
</body>
</html>
'''
    (root / (page + ".html")).write_text(html, encoding="utf-8")
