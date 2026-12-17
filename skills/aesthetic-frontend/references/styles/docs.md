# Technical Docs

Best for: developer platforms, API references, SDK portals, knowledge bases.

## Tokens
```css
:root {
  --bg: #ffffff;
  --surface: #f4f6f8;
  --text: #111827;
  --muted: #4b5563;
  --border: #d0d7de;
  --control-border: #6e7781;
  --accent: #0969da;
  --on-accent: #ffffff;
  --font-display: "Plus Jakarta Sans", system-ui, sans-serif;
  --font-body: "IBM Plex Sans", system-ui, sans-serif;
  --radius: 6px;
  --shadow: none;
  --motion: 120ms ease-out;
}
```

## Layout
Fixed navigation rail, readable 68ch prose measure, anchored callout bars, copyable code and parameter tables.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border-width:1px;border-left:4px solid #0969da}.title{font-weight:700;letter-spacing:-.02em}
```

## Avoid
Marketing hero banners on doc pages, dark-purple glow cards, hidden navigation.

## Slop trap
Turning documentation into a promotional landing page instead of a reference tool.
