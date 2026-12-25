from pathlib import Path
import sys
from backend.config import ROOT


def setup():
    gateway = ROOT / "gateway.cgi"
    lines = gateway.read_text(encoding="utf-8").splitlines()
    lines[0] = '#!"' + Path(sys.executable).as_posix() + '"'
    gateway.write_text("\n".join(lines) + "\n", encoding="utf-8")
    config = f'''ScriptAlias /eduadapt/api.cgi "{gateway.as_posix()}"
Alias /eduadapt/ "{(ROOT / 'frontend').as_posix()}/"
<Directory "{ROOT.as_posix()}">
    Options +ExecCGI
    Require all granted
</Directory>
<Directory "{(ROOT / 'frontend').as_posix()}">
    Require all granted
    DirectoryIndex index.html
</Directory>
'''
    (ROOT / "eduadapt-apache.conf").write_text(config, encoding="utf-8")
    print("Generated eduadapt-apache.conf. Include it in Apache's httpd.conf.")
