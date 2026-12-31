"""Draws the banner, project cards and toolbox in assets/. Run after editing text."""
F = 'font-family="Segoe UI, Helvetica, Arial, sans-serif"'

def svg(w, h, body, css=""):
    motion = f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>" if css else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {F}>{motion}{body}</svg>\n'

def text(x, y, s, size, fill="#f5f7ff", weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{s}</text>'

def banner():
    b = ('<defs><clipPath id="c"><rect width="800" height="400" rx="32"/></clipPath>'
         '<radialGradient id="a"><stop offset="0" stop-color="#7c5cff" stop-opacity=".8"/><stop offset="1" stop-color="#7c5cff" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="b"><stop offset="0" stop-color="#00d4a8" stop-opacity=".65"/><stop offset="1" stop-color="#00d4a8" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="n" x1="0" x2="1"><stop offset="0" stop-color="#a48bff"/><stop offset="1" stop-color="#3ce6c0"/></linearGradient></defs>'
         '<g clip-path="url(#c)"><rect width="800" height="400" fill="#0a0c18"/>'
         '<circle class="a" cx="680" cy="40" r="330" fill="url(#a)"/><circle class="b" cx="110" cy="420" r="320" fill="url(#b)"/></g>')
    mid = 'text-anchor="middle"'
    b += text(400, 92, "HI, I'M", 26, "#aab2d5", 600, mid + ' letter-spacing="10"')
    b += text(400, 196, "Rahil Anwar", 100, "url(#n)", 800, mid)
    b += text(400, 262, "Android Developer", 42, weight=600, extra=mid)
    b += text(400, 330, "Private · Offline-first · Open source", 30, "#c3cae8", extra=mid)
    css = (".a{animation:a 9s ease-in-out infinite alternate}.b{animation:b 11s ease-in-out infinite alternate}"
           "@keyframes a{to{transform:translate(-120px,70px)}}@keyframes b{to{transform:translate(140px,-50px)}}")
    return svg(800, 400, b, css)

def card(mark, name, lines, tags, c1, c2):
    b = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
         '<rect x="2" y="2" width="796" height="316" rx="30" fill="#0e1120" stroke="url(#g)" stroke-width="4"/>'
         '<rect x="40" y="40" width="96" height="96" rx="26" fill="url(#g)"/>')
    b += text(88, 106, mark, 50, "#0a0c18", 800, 'text-anchor="middle"')
    b += text(164, 108, name, 56, weight=700)
    b += text(40, 188, lines[0], 32, "#c3cae8") + text(40, 232, lines[1], 32, "#c3cae8")
    b += text(40, 288, tags, 26, c1, 600)
    return svg(800, 320, b)

def toolbox():
    rows = [("MOBILE", "#3ce6c0", ["Kotlin", "Jetpack Compose", "Flutter", "Java"]),
            ("WEB", "#a48bff", ["TypeScript", "React", "Next.js", "Node.js"]),
            ("TOOLS", "#ffc857", ["Python", "Linux", "GitHub Actions", "Cloudflare"])]
    b = '<rect width="800" height="450" rx="30" fill="#0e1120"/>'
    for r, (label, color, items) in enumerate(rows):
        y = 50 + r * 140
        b += text(40, y, label, 24, color, 700, 'letter-spacing="5"')
        x = 40
        widths = [len(i) * 14 + 40 for i in items]
        k = min(1, (720 - 36) / sum(widths))
        for item, w in zip(items, widths):
            w = int(w * k)
            b += f'<rect x="{x}" y="{y+18}" width="{w}" height="62" rx="31" fill="#1a1f36" stroke="{color}" stroke-opacity=".5" stroke-width="2"/>'
            b += text(x + w // 2, y + 58, item, 25, weight=600, extra='text-anchor="middle"')
            x += w + 12
    return svg(800, 450, b)

CARDS = {
 "hidaya": ("H", "Hidaya", ["Prayer times, adhan and Quran.", "Works offline, no account needed."], "Kotlin · Jetpack Compose", "#3ce6c0", "#1f9d8a"),
 "cloudfiles": ("C", "CloudFiles", ["Files encrypted on your phone,", "stored in your own Telegram."], "Flutter · XChaCha20-Poly1305", "#62b6ff", "#5b6cff"),
 "pocket-ide": ("&gt;_", "Pocket IDE", ["Linux, terminal, Git and AI", "coding agents on Android."], "Kotlin · PRoot Linux", "#a48bff", "#e06bd8"),
 "gif2sticker": ("G", "Gif2Sticker", ["GIFs, videos and photos into", "smooth WhatsApp stickers."], "Kotlin · On-device", "#ff8fab", "#ffb457"),
 "debtnote": ("₹", "DebtNote", ["Encrypted ledger for money", "you borrow and lend."], "Kotlin · No network permission", "#ffc857", "#ff8a5b"),
 "momo": ("M", "Momo", ["An open-source AI agent", "for Android."], "Building now", "#ff9d7a", "#ff6f91"),
}

if __name__ == "__main__":
    out = {"banner": banner(), "toolbox": toolbox(), **{f"card-{k}": card(*v) for k, v in CARDS.items()}}
    for name, data in out.items():
        open(f"assets/{name}.svg", "w").write(data)
