#!/usr/bin/env python3
"""Flag common AI-slop and accessibility tells in frontend source. Heuristic: review each finding."""
import argparse, pathlib, re, sys

EXT = {".html", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro"}
SKIP = {"node_modules", "dist", "build", ".next", ".git", "vendor"}
# id, regex (checked line by line), advice
RULES = [
 ("default-font", r"(font-family\s*:\s*|family=|fonts?\W.{0,20})[\"']?\b(Inter|Roboto|Poppins)\b", "Choose a typeface for this subject."),
 ("purple-gradient", r"(from-(purple|violet|indigo)-\d+.*to-(blue|pink|cyan|indigo)-\d+)|gradient\([^;]*#(8b5cf6|7c3aed|6366f1|a855f7|667eea|764ba2)", "Use a flat color tied to the palette."),
 ("gradient", r"(linear|radial|conic)-gradient\(|bg-gradient-to", "Is this gradient doing a job?"),
 ("gradient-text", r"background-clip\s*:\s*text|bg-clip-text", "Use solid headline color."),
 ("emoji-icon", "[\U0001F300-\U0001FAFF✨⚡✅]", "Use one SVG icon set."),
 ("buzzword", r"\b(unlock|seamless(ly)?|supercharge|elevate your|empower|effortless(ly)?|revolutioni[sz]e|game.?changer|next.gen(eration)?)\b", "Say what it actually does."),
 ("caps", r"text-transform\s*:\s*uppercase|\buppercase\b[^\"']*\btracking-|\btracking-[^\"']*\buppercase\b", "Prefer sentence case."),
 ("meta-dots", r"\S · [^·<]+ · ", "Lay metadata out as separate fields."),
 ("arrow-cta", "(→|&rarr;)\\s*</(a|button)>", "Drop the arrow or use it only for navigation."),
 ("transition-all", r"transition\s*:\s*all\b|\btransition-all\b", "List the properties that change."),
 ("numbered-markers", r">\s*0[1-9]\s*<", "Number only real sequences."),
 ("fake-proof", r"trusted by|\b\d+(\.\d+)?[kKmM]\+|\b99\.9+%", "Use real figures or a labelled placeholder."),
 ("filler", r"lorem ipsum|\bJohn Doe\b|\bJane Doe\b|\bAcme\b", "Write content for this product."),
 ("img-alt", r"<img(?![^>]*\balt=)[^>]*>", "Add alt text (empty if decorative)."),
]
# id, regex, max uses per file, advice
COUNTS = [
 ("card-everything", r"rounded-(xl|2xl|3xl)", 6, "Vary containers; not everything is a card."),
 ("blur", r"backdrop-filter|backdrop-blur", 3, "Limit blur to one or two layers."),
 ("scroll-fade", r"data-aos|animate-fade|fade-?(in-?)?up", 3, "Keep one orchestrated moment."),
]

def lum(h):
    h = h.lstrip("#")
    if len(h) == 3: h = "".join(c * 2 for c in h)
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]

def ratio(a, b):
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + .05) / (lo + .05)

def contrast(text):
    """Check token pairs in each :root / theme block (hex tokens only)."""
    for m in re.finditer(r"(:root|\[data-theme[^\]]*\]|\.dark)[^{}]*\{([^}]*)\}", text):
        t = dict(re.findall(r"--([\w-]+)\s*:\s*(#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3}))\b", m[2]))
        line = text[:m.start()].count("\n") + 1
        pairs = [(f, b, 4.5) for f in ("text", "muted") for b in ("bg", "surface")]
        pairs += [("on-accent", "accent", 4.5), ("control-border", "bg", 3), ("control-border", "surface", 3)]
        for fg, bg, need in pairs:
            if fg in t and bg in t and ratio(t[fg], t[bg]) < need:
                yield line, f"--{fg} on --{bg} is {ratio(t[fg], t[bg]):.2f}:1, needs {need}:1"

def check(path, allow):
    text = path.read_text(errors="ignore")
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        if len(line) > 2000: continue  # minified
        out += [(n, i, a) for i, rx, a in RULES if re.search(rx, line, re.I)]
    for i, rx, limit, a in COUNTS:
        hits = list(re.finditer(rx, text, re.I))
        if len(hits) > limit:
            out.append((text[:hits[limit].start()].count("\n") + 1, i, f"{len(hits)} uses. {a}"))
    out += [(n, "contrast", msg) for n, msg in contrast(text)]
    if re.search(r"outline\s*:\s*(none|0)\b|\boutline-none\b", text) and not re.search(r"focus-visible|focus:ring|:focus[^{]*\{[^}]*(box-shadow|border)", text):
        out.append((1, "focus", "Outline removed with no visible replacement."))
    return [f for f in out if f[1] not in allow]

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--allow", default="", help="comma-separated rule ids to ignore")
    a = ap.parse_args()
    files = []
    for p in map(pathlib.Path, a.paths):
        if not p.exists(): sys.exit(f"No such path: {p}")
        files += [p] if p.is_file() else [f for f in p.rglob("*") if f.suffix in EXT and not SKIP & set(f.relative_to(p).parts)]
    if not files: sys.exit("No frontend files found.")
    total = 0
    for f in files:
        for n, rule, msg in sorted(check(f, set(a.allow.split(",")))):
            print(f"{f}:{n}  [{rule}] {msg}"); total += 1
    print(f"{total} finding(s) in {len(files)} file(s).")
    sys.exit(1 if total else 0)

if __name__ == "__main__":
    main()
