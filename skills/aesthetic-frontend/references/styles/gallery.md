# Museum Wall

Best for: art, photography, architecture portfolios.

## Tokens
```css
:root {
  --bg: #e9e9e7;
  --surface: #ffffff;
  --text: #111111;
  --muted: #4a4a4a;
  --border: #cccccc;
  --control-border: #6f6f6f;
  --accent: #1f1f1f;
  --on-accent: #ffffff;
  --font-display: "Hanken Grotesk", system-ui, sans-serif;
  --font-body: "Hanken Grotesk", system-ui, sans-serif;
  --radius: 0px;
  --shadow: 0 18px 30px -18px rgb(0 0 0 / .35);
  --motion: 300ms ease;
}
```

## Layout
Work is the only color. Each piece hangs with wide margins and a small caption placed like a wall label.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border:14px solid #fff}.title{font-weight:300;font-size:1.6em}
```

## Avoid
Colored accents competing with the work, hover zoom on every image.

## Slop trap
Uniform thumbnail grid with no hierarchy between pieces.

## Checker
This style uses these on purpose: `--allow zero-radius`
