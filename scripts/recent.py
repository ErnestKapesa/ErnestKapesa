"""Rewrite the README block between RECENT markers with the latest pushed public repos."""
import json, re, subprocess

SKIP = {"ErnestKapesa"}
out = subprocess.run(
    ["gh", "api", "users/ErnestKapesa/repos?sort=pushed&per_page=30&type=owner"],
    check=True, capture_output=True, text=True).stdout
repos = [r for r in json.loads(out) if not r["fork"] and r["description"] and r["name"] not in SKIP][:5]

lines = []
for r in repos:
    desc = (r["description"] or "").strip()
    desc = f" · {desc}" if desc else ""
    lines.append(f"- [**{r['name']}**]({r['html_url']}){desc} <sub>updated {r['pushed_at'][:10]}</sub>")

path = "README.md"
text = open(path, encoding="utf-8").read()
block = "<!--RECENT:START-->\n" + "\n".join(lines) + "\n<!--RECENT:END-->"
text = re.sub(r"<!--RECENT:START-->.*?<!--RECENT:END-->", block, text, flags=re.S)
open(path, "w", encoding="utf-8").write(text)
