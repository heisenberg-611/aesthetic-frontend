# Quiet Minimal

Best for: tools, SaaS, settings screens.

## Tokens
```css
:root {
  --bg: #f7f8f8;
  --surface: #ffffff;
  --text: #16191d;
  --muted: #535b66;
  --border: #e1e4e8;
  --control-border: #7d8590;
  --accent: #0f6b5c;
  --on-accent: #ffffff;
  --font-display: "Instrument Sans", system-ui, sans-serif;
  --font-body: "Instrument Sans", system-ui, sans-serif;
  --radius: 8px;
  --shadow: none;
  --motion: 150ms ease-out;
}
```

## Layout
Narrow content column, generous section spacing, hairline dividers in place of nested boxes.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border-width:1px}.title{font-weight:600;letter-spacing:-.02em}
```

## Avoid
Gradients, decorative icons, light gray body text.

## Slop trap
Boxing every section in an identical card.
