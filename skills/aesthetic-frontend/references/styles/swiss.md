# Swiss Grid

Best for: institutions, events, portfolios.

## Tokens
```css
:root {
  --bg: #ffffff;
  --surface: #ffffff;
  --text: #000000;
  --muted: #4d4d4d;
  --border: #000000;
  --control-border: #000000;
  --accent: #d40000;
  --on-accent: #ffffff;
  --font-display: "Schibsted Grotesk", system-ui, sans-serif;
  --font-body: "Schibsted Grotesk", system-ui, sans-serif;
  --radius: 0px;
  --shadow: none;
  --motion: 100ms linear;
}
```

## Layout
Strict 12-column grid, flush left, huge size contrast between heading and body. Align every edge to a column.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border-width:4px 0 0}.title{font-weight:800;letter-spacing:-.03em}
```

## Avoid
Centered text, shadows, rounded corners, decorative shapes.

## Slop trap
Becomes plain white minimal if the grid and scale contrast are timid.

## Checker
This style uses these on purpose: `--allow zero-radius`
