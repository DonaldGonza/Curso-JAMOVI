import re, sys, json

fname = sys.argv[1]
html = open(fname, encoding='utf-8').read()
m = re.search(r'"rawLines":(\[.*?\]),"styling', html)
if not m:
    print("NOT FOUND")
    sys.exit(1)
lines = json.loads(m.group(1))
print("\n".join(lines))
