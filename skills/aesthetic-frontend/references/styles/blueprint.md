# Blueprint

Best for: engineering, hardware, architecture.

## Tokens
```css
:root {
  --bg: #12457a;
  --surface: #174f89;
  --text: #f4f8fc;
  --muted: #cfe0f2;
  --border: #6e9bc8;
  --control-border: #9fc2e6;
  --accent: #ffffff;
  --on-accent: #12457a;
  --font-display: "Barlow Condensed", system-ui, sans-serif;
  --font-body: "Barlow", system-ui, sans-serif;
  --radius: 0px;
  --shadow: none;
  --motion: 200ms linear;
}
```

## Layout
Drawing sheet: grid background, dimension lines and leader callouts that label real parts.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.page{background-image:linear-gradient(#ffffff18 1px,transparent 1px),linear-gradient(90deg,#ffffff18 1px,transparent 1px);background-size:22px 22px}.title{font-weight:600}.panel{border:1px solid #cfe0f2;outline:4px solid #174f89;outline-offset:-8px}
```

## Avoid
Fake measurements, handwriting for body text.

## Slop trap
Grid wallpaper with ordinary cards on top.

## Checker
This style uses these on purpose: `--allow zero-radius`
