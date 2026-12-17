# Contributing to Aesthetic Frontend

New styles, sharper `slop_check.py` rules, and accessibility improvements are all welcome.

## Adding a new style

Every style lives in a single Markdown file under `skills/aesthetic-frontend/references/styles/<id>.md` and follows the format defined in `skills/aesthetic-frontend/references/custom.md`.

1. **Create `skills/aesthetic-frontend/references/styles/<id>.md`** with these exact sections:
   - `# <Style Name>` and `Best for: ...`
   - `## Tokens` — `:root` block defining `--bg`, `--surface`, `--text`, `--muted`, `--border`, `--control-border`, `--accent`, `--on-accent`, `--font-display`, `--font-body`, `--radius`, `--shadow`, `--motion`
   - `## Layout` — structural rules that make the style recognizable beyond color
   - `## Signature CSS` — concrete CSS rules targeting `.page`, `.panel`, `.title`, `.button`, `.row`
   - `## Avoid` — habits that break the aesthetic
   - `## Slop trap` — how the style degrades into generic AI output if applied timidly
2. **Register it in `skills/aesthetic-frontend/references/style-index.md`** under the matching family (`Clean`, `Print`, `Bold`, `Technical`, `Nostalgic`, `Professional`, or `Atmospheric`).
3. **Add it to `skills/aesthetic-frontend/assets/gallery.html`** so users can preview and copy it visually.
4. **Verify contrast and anti-slop rules:**
   ```bash
   python3 skills/aesthetic-frontend/scripts/slop_check.py skills/aesthetic-frontend/assets/gallery.html
   ```
   Make sure `--text` and `--muted` meet 4.5:1 against both `--bg` and `--surface`, and `--on-accent` meets 4.5:1 against `--accent`.

## Reporting issues or requesting styles

Open an issue with:
- A reference screenshot or aesthetic name
- Target domain (e.g., dev tools, editorial, hardware dashboard, e-commerce)
- What makes current AI output fail for that domain
