# Art Deco

Best for: hotels, events, premium food.

## Tokens
```css
:root {
  --bg: #0f3d3e;
  --surface: #14494a;
  --text: #f6ecd2;
  --muted: #d8c9a0;
  --border: #b9975b;
  --control-border: #c9a86a;
  --accent: #e0b960;
  --on-accent: #1d1503;
  --font-display: "Limelight", system-ui, sans-serif;
  --font-body: "Josefin Sans", system-ui, sans-serif;
  --radius: 0px;
  --shadow: none;
  --motion: 300ms ease;
}
```

## Layout
Strict symmetry, stepped frames, tall proportions, fine double rules.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border:3px double #c9a86a;text-align:center}.title{letter-spacing:.04em}
```

## Avoid
Gold gradients, ornament on every element.

## Slop trap
A sunburst pasted behind an ordinary page.

## Checker
This style uses these on purpose: `--allow zero-radius`
