"""Put the data into the app template: python3 tools/build_site.py [data/scs-data.json] writes index.html. Bump VERSION in sw.js for every release."""
import json, os, sys
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, "data/scs-data.json"), encoding="utf8"))
t = open(os.path.join(root, "tools/app_template.html"), encoding="utf8").read()
assert t.count("/*DATA*/") == 1
j = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
open(os.path.join(root, "index.html"), "w", encoding="utf8").write(t.replace("/*DATA*/", j))
