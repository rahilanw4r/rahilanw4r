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

def render(numbers, languages):
    total = sum(languages.values()) or 1
    top = sorted(languages.items(), key=lambda kv: -kv[1])[:5]
    colors = ["#3ddc97", "#7f9cf5", "#f6c453", "#f08a8a", "#b794f4"]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="260" viewBox="0 0 900 260" font-family="Segoe UI, Helvetica, Arial, sans-serif">',
           '<rect width="900" height="260" rx="18" fill="#0b1220"/>']
    for i, (label, value) in enumerate(numbers):
        x, y = 40 + (i % 2) * 180, 75 + (i // 2) * 100
        out.append(f'<text x="{x}" y="{y}" font-size="42" font-weight="700" fill="#f4f7f5">{value}</text>')
        out.append(f'<text x="{x}" y="{y + 28}" font-size="16" fill="#8fa39c">{label}</text>')
    out.append('<text x="440" y="45" font-size="18" font-weight="600" fill="#f4f7f5">Most used languages</text>')
    for i, (name, size) in enumerate(top):
        y, share = 78 + i * 36, size / total
        out.append(f'<text x="440" y="{y}" font-size="15" fill="#b8c7c2">{escape(name)}</text>')
        out.append(f'<rect x="560" y="{y - 11}" width="240" height="10" rx="5" fill="#1d2a3a"/>')
        out.append(f'<rect x="560" y="{y - 11}" width="{max(6, 240 * share):.0f}" height="10" rx="5" fill="{colors[i]}"/>')
        out.append(f'<text x="815" y="{y}" font-size="14" fill="#8fa39c">{share:.0%}</text>')
    return "\n".join(out + ["</svg>"]) + "\n"

def main():
    user = get(f"/users/{USER}")
    repos = [r for r in get(f"/users/{USER}/repos?per_page=100&type=owner") if not r["fork"] and not r["private"]]
    languages = {}
    for repo in repos:
        if repo["name"] in SKIP_LANGUAGES_FOR:
            continue
        for name, size in get(f"/repos/{USER}/{repo['name']}/languages").items():
            languages[name] = languages.get(name, 0) + size
    numbers = [("Public repositories", len(repos)), ("Stars earned", sum(r["stargazers_count"] for r in repos)),
               ("Followers", user["followers"]), ("Forks", sum(r["forks_count"] for r in repos))]
    with open("assets/stats.svg", "w") as f:
        f.write(render(numbers, languages))

if __name__ == "__main__":
    main()
