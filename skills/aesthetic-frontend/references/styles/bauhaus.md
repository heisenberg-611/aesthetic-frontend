# Bauhaus Geometry

Best for: education, design events, galleries.

## Tokens
```css
:root {
  --bg: #f4f4f0;
  --surface: #ffffff;
  --text: #141414;
  --muted: #444444;
  --border: #141414;
  --control-border: #141414;
  --accent: #1746a2;
  --on-accent: #ffffff;
  --font-display: "Jost", system-ui, sans-serif;
  --font-body: "Jost", system-ui, sans-serif;
  --radius: 0px;
  --shadow: none;
  --motion: 200ms ease-in-out;
}
```

## Layout
Circles, squares and triangles carry navigation and grouping. Primary red, yellow and blue used as fields.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border-width:2px;border-top:18px solid #d62d20;border-left:18px solid #f2b705}.title{font-weight:700}
```

## Avoid
Shapes as confetti, pastel versions of the primaries.

## Slop trap
Three shapes dropped in a corner of a generic hero.

## Checker
This style uses these on purpose: `--allow zero-radius`
