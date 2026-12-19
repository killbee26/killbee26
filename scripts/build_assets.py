"""
build_assets.py
===============
Renders the profile's header, project cards and skills panel as SVG, each in
a light and a dark variant (README.md picks one with <picture>).

    python scripts/build_assets.py      # -> assets/*.svg

Edit PROJECTS / SKILLS below and re-run. Plain SVG, no dependencies.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"

THEMES = {
    "dark": {"bg": "#0d1117", "panel": "#151b23", "border": "#30363d",
             "fg": "#e6edf3", "muted": "#9198a1", "chip": "#212830",
             "a": "#a371f7", "b": "#4493f8", "c": "#3fb950", "d": "#d29922"},
    "light": {"bg": "#ffffff", "panel": "#f6f8fa", "border": "#d1d9e0",
              "fg": "#1f2328", "muted": "#59636e", "chip": "#eaeef2",
              "a": "#8250df", "b": "#0969da", "c": "#1a7f37", "d": "#9a6700"},
}

PROJECTS = [
    {"slug": "tatrack", "accent": "a", "public": True,
     "title": "TaTrack NL→SQL Agent", "kind": "Agentic AI · internship",
     "lines": ["Plain-English questions → validated, read-only",
               "SQL over a 36-table recruitment database."],
     "metrics": ["89% end-to-end accuracy", "Parser-checked repair loop"],
     "tags": ["Python", "LangGraph", "pgvector", "FastAPI"]},
    {"slug": "mera-samaaj", "accent": "b", "public": False,
     "title": "Mera Samaaj", "kind": "Mobile platform · lead",
     "lines": ["Community app for events, directories and",
               "content sharing on Android & iOS."],
     "metrics": ["8,000 users", "Sync 7s → 3s", "−90% backend reads"],
     "tags": ["Flutter", "Go", "Bun", "NATS", "PowerSync"]},
    {"slug": "defen-stra", "accent": "c", "public": False,
     "title": "Defen-Stra", "kind": "AI network firewall",
     "lines": ["Live NIC traffic → flow features → ML verdict",
               "→ auto-enforced nftables block rules."],
     "metrics": ["92% precision", "9-class XGBoost", "53 flow features"],
     "tags": ["Python", "Go", "XGBoost", "nftables"]},
    {"slug": "vehicle-service", "accent": "d", "public": False,
     "title": "Vehicle Service & Billing", "kind": "Business web app",
     "lines": ["Billing, inventory and a receivables dashboard",
               "that replaced spreadsheet workflows."],
     "metrics": ["Server-side PDF receipts", "Real-time receivables"],
     "tags": ["Next.js", "Express", "shadcn/ui"]},
    {"slug": "ngo-csr", "accent": "a", "public": False,
     "title": "NGO / CSR Workflow Platform", "kind": "Multi-tenant SaaS",
     "lines": ["No-code workflow builder with LLM-drafted",
               "forms and AI report summaries."],
     "metrics": ["Built in 40 hours", "RBAC tenant isolation"],
     "tags": ["TypeScript", "LLMs", "RBAC"]},
    {"slug": "riff", "accent": "b", "public": True,
     "title": "riff-music-backend", "kind": "Audio backend",
     "lines": ["Backend for processing and streaming",
               "audio content."],
     "metrics": ["Audio streaming"],
     "tags": ["Rust", "Laravel"]},
]

SKILLS = [
    ("AI & ML", "a", ["LangGraph", "RAG", "NL2SQL", "scikit-learn", "XGBoost",
                      "Feature engineering"]),
    ("Languages", "b", ["Go", "TypeScript", "Python", "Dart", "SQL"]),
    ("Backend", "c", ["Bun", "Elysia", "Node.js", "Express", "Next.js",
                      "Flutter (BLoC)", "REST"]),
    ("Distributed", "d", ["Kafka", "NATS", "CDC", "WebSockets",
                          "Event-driven"]),
    ("Data", "b", ["PostgreSQL", "Redis", "SQLite", "Neo4j",
                   "Vector stores"]),
    ("Infra", "c", ["Docker", "Kubernetes", "CI/CD", "AWS", "Linux",
                    "OpenTelemetry"]),
]


def text(x, y, value, fill, size=13, weight=400, anchor="start", opacity=1):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" opacity="{opacity}">'
            f"{escape(value)}</text>")


def doc(width, height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
            f'height="{height}" viewBox="0 0 {width} {height}" '
            f'font-family="{FONT}">' + "".join(body) + "</svg>")


def pill_width(label, size):
    """Rough text width: SVG cannot measure, so estimate per character."""
    return len(label) * size * 0.58 + 18


def pills(x, y, labels, t, size=11.5, fill_key="chip", fg_key="fg",
          max_x=None, gap=6):
    out, cx = [], x
    for label in labels:
        w = pill_width(label, size)
        if max_x and cx + w > max_x:
            break
        out.append(f'<rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="22" '
                   f'rx="11" fill="{t[fill_key]}"/>')
        out.append(text(cx + w / 2, y + 15, label, t[fg_key], size,
                        anchor="middle"))
        cx += w + gap
    return out


def header(t):
    w, h = 1000, 210
    body = [f'<rect width="{w}" height="{h}" rx="14" fill="{t["panel"]}" '
            f'stroke="{t["border"]}"/>']
    # A small "metro line" motif, echoing the GitSkins map further down.
    for i, key in enumerate(("a", "b", "c", "d")):
        y = 44 + i * 30
        body.append(f'<path d="M{w - 330} {y} H{w - 200} L{w - 170} {y + 15} '
                    f'H{w - 60}" fill="none" stroke="{t[key]}" '
                    f'stroke-width="5" stroke-linecap="round" opacity="0.9"/>')
        for cx in (w - 300, w - 230, w - 120):
            cy = y if cx < w - 170 else y + 15
            body.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{t["panel"]}" '
                        f'stroke="{t[key]}" stroke-width="3"/>')
    body += [
        text(48, 70, "Hi, I'm Kavan Bhavsar", t["fg"], 34, 700),
        text(48, 106, "AI engineer: LLM agents, NL→SQL and distributed backends",
             t["muted"], 17),
        f'<rect x="48" y="128" width="64" height="4" rx="2" fill="{t["a"]}"/>',
        f'<rect x="116" y="128" width="40" height="4" rx="2" fill="{t["b"]}"/>',
        f'<rect x="160" y="128" width="24" height="4" rx="2" fill="{t["c"]}"/>',
        text(48, 164, "B.Tech CSE (AI & ML) · 2027   ·   Ahmedabad, India   ·   "
             "Junior SWE intern, Elegant Microweb", t["muted"], 13.5),
    ]
    return doc(w, h, body)


def card(p, t):
    w, h = 480, 232
    accent = t[p["accent"]]
    body = [
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" '
        f'fill="{t["panel"]}" stroke="{t["border"]}"/>',
        f'<rect x="1" y="1" width="6" height="{h - 2}" rx="3" fill="{accent}"/>',
        text(28, 40, p["title"], t["fg"], 19, 700),
        text(28, 62, p["kind"], accent, 12.5, 600),
    ]
    badge = "Public repo" if p["public"] else "Private repo"
    bw = pill_width(badge, 11)
    body += [f'<rect x="{w - bw - 20:.1f}" y="24" width="{bw:.1f}" height="22" '
             f'rx="11" fill="none" stroke="{t["border"]}"/>',
             text(w - bw / 2 - 20, 39, badge, t["muted"], 11, anchor="middle")]
    for i, line in enumerate(p["lines"]):
        body.append(text(28, 94 + i * 20, line, t["fg"], 14, opacity=0.92))
    body += pills(28, 142, p["metrics"], t, 12, fill_key="bg", fg_key="fg",
                  max_x=w - 20)
    # Outline the metric pills in the accent so they read as results.
    body = [b.replace(f'fill="{t["bg"]}"/>',
                      f'fill="{t["bg"]}" stroke="{accent}"/>') for b in body]
    body += pills(28, 186, p["tags"], t, 11.5, max_x=w - 20)
    return doc(w, h, body)


def stack(t):
    w, row = 1000, 44
    h = 30 + row * len(SKILLS) + 10
    body = [f'<rect width="{w}" height="{h}" rx="14" fill="{t["panel"]}" '
            f'stroke="{t["border"]}"/>']
    for i, (group, key, items) in enumerate(SKILLS):
        y = 26 + i * row
        body.append(f'<circle cx="40" cy="{y + 11}" r="5" fill="{t[key]}"/>')
        body.append(text(54, y + 16, group, t["fg"], 14, 600))
        body += pills(170, y, items, t, 12, max_x=w - 24)
    return doc(w, h, body)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"header-{mode}.svg").write_text(header(t), encoding="utf-8")
        (OUT / f"stack-{mode}.svg").write_text(stack(t), encoding="utf-8")
        for p in PROJECTS:
            (OUT / f"card-{p['slug']}-{mode}.svg").write_text(card(p, t),
                                                            encoding="utf-8")
    print(f"wrote {len(list(OUT.glob('*.svg')))} files to {OUT}")


if __name__ == "__main__":
    main()
