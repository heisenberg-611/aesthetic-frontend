# 90s Desktop

Best for: portfolios, games, fun side projects.

## Tokens
```css
:root {
  --bg: #62a8a8;
  --surface: #c3c3c3;
  --text: #000000;
  --muted: #262626;
  --border: #555555;
  --control-border: #333333;
  --accent: #000080;
  --on-accent: #ffffff;
  --font-display: "Pixelify Sans", system-ui, sans-serif;
  --font-body: Tahoma, Verdana, sans-serif;
  --radius: 0px;
  --shadow: inset -2px -2px #555, inset 2px 2px #fff;
  --motion: 0ms;
}
```

## Layout
Windows, title bars and toolbars that really open, close and focus.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.title{background:#000080;color:#fff;padding:4px 8px;font-size:1.25em}.button{box-shadow:inset -2px -2px #000,inset 2px 2px #6b6bd0}
```

## Avoid
Copying a real OS logo or icon set, tiny unreadable pixel text.

## Slop trap
A window frame around a modern landing page.

## Checker
This style uses these on purpose: `--allow zero-radius`
