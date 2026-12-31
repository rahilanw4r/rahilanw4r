"""Draw assets/stats.svg from the public GitHub API."""
import json, os, urllib.request
from xml.sax.saxutils import escape

USER = "rahilanw4r"
# Mostly inherited upstream code, so it would distort the language chart.
SKIP_LANGUAGES_FOR = {"opengram"}

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)

def render(languages):
    total = sum(languages.values()) or 1
    top = sorted(languages.items(), key=lambda kv: -kv[1])[:5]
    colors = ["#3ce6c0", "#a48bff", "#ffc857", "#ff8fab", "#62b6ff"]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="370" viewBox="0 0 800 370" font-family="Segoe UI, Helvetica, Arial, sans-serif">',
           '<rect width="800" height="370" rx="30" fill="#0e1120"/>']
    for i, (name, size) in enumerate(top):
        y, share = 62 + i * 66, size / total
        out.append(f'<text x="40" y="{y}" font-size="28" fill="#f5f7ff">{escape(name)}</text>')
        out.append(f'<rect x="240" y="{y - 19}" width="420" height="18" rx="9" fill="#1a1f36"/>')
        out.append(f'<rect x="240" y="{y - 19}" width="{max(18, 420 * share):.0f}" height="18" rx="9" fill="{colors[i]}"/>')
        out.append(f'<text x="760" y="{y}" font-size="28" text-anchor="end" fill="#c3cae8">{share:.0%}</text>')
    return "\n".join(out + ["</svg>"]) + "\n"

def main():
    repos = [r for r in get(f"/users/{USER}/repos?per_page=100&type=owner") if not r["fork"] and not r["private"]]
    languages = {}
    for repo in repos:
        if repo["name"] in SKIP_LANGUAGES_FOR:
            continue
        for name, size in get(f"/repos/{USER}/{repo['name']}/languages").items():
            languages[name] = languages.get(name, 0) + size
    with open("assets/stats.svg", "w") as f:
        f.write(render(languages))

if __name__ == "__main__":
    main()
