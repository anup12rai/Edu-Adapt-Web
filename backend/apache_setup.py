import sys
from backend.config import ROOT


def setup():
    python = sys.executable.replace("\\", "/")
    gateway = (ROOT / "gateway.cgi").as_posix()
    frontend = (ROOT / "frontend").as_posix()
    template = (ROOT / "gateway.template").read_text(encoding="utf-8")
    (ROOT / "gateway.cgi").write_text('#!"' + python + '"\n' + template, encoding="utf-8")
    (ROOT / "eduadapt-apache.conf").write_text(
        f'ScriptAlias /eduadapt/api.cgi "{gateway}"\nAlias /eduadapt/ "{frontend}/"\n'
        f'<Directory "{ROOT.as_posix()}">\n    Options +ExecCGI\n    Require all granted\n</Directory>\n'
        f'<Directory "{frontend}">\n    Require all granted\n    DirectoryIndex index.html\n</Directory>\n',
        encoding="utf-8")
    print("Generated eduadapt-apache.conf. Include it in XAMPP Apache's httpd.conf.")
