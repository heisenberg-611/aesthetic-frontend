# Transit Wayfinding

Best for: directories, travel, multi-step flows.

## Tokens
```css
:root {
  --bg: #f2f2f2;
  --surface: #ffffff;
  --text: #111418;
  --muted: #454c55;
  --border: #111418;
  --control-border: #111418;
  --accent: #00599c;
  --on-accent: #ffffff;
  --font-display: "Overpass", system-ui, sans-serif;
  --font-body: "Overpass", system-ui, sans-serif;
  --radius: 6px;
  --shadow: none;
  --motion: 150ms ease;
}
```

## Layout
Signage logic: colored line per section, large labels, arrows only where they point somewhere, numbered steps for real sequences.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border-width:0;border-left:12px solid var(--accent)}.title{font-weight:800}
```

## Avoid
Color without meaning, tiny text.

## Slop trap
Adding a route map motif to content that has no sequence.
