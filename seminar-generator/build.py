"""Builds index.html from src/: inlines the report CSS and the logo."""
import base64, pathlib
D = pathlib.Path(__file__).parent
s = (D / "src/src.html").read_text(encoding="utf-8")
css = (D / "src/rcss.css").read_text(encoding="utf-8")
s = s.replace("REPORTCSS\n</style>", '</style>\n<style id="rcss">\n' + css + "</style>")
s = s.replace("LOGOB64", base64.b64encode((D / "src/logo.webp").read_bytes()).decode())
(D / "index.html").write_text(s, encoding="utf-8")
print("ok")
