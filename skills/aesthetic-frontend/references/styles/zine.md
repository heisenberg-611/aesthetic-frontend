# Cut and Paste Zine

Best for: subcultures, clubs, creative communities.

## Tokens
```css
:root {
  --bg: #d9d9d6;
  --surface: #ffffff;
  --text: #0d0d0d;
  --muted: #333333;
  --border: #0d0d0d;
  --control-border: #0d0d0d;
  --accent: #e5ff00;
  --on-accent: #0d0d0d;
  --font-display: "Anton", system-ui, sans-serif;
  --font-body: "Courier Prime", system-ui, sans-serif;
  --radius: 0px;
  --shadow: 3px 4px 0 rgb(0 0 0 / .25);
  --motion: 60ms steps(2);
}
```

## Layout
Collage blocks that overlap slightly, mixed column widths, hand-placed feel. Body stays straight and readable.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{transform:rotate(-1deg)}.title{text-transform:uppercase;background:#0d0d0d;color:#fff;display:inline-block;padding:2px 10px}
```

## Avoid
Tilting body text, unreadable layering.

## Slop trap
Random rotation with no hierarchy.

## Checker
This style uses these on purpose: `--allow mono-body,zero-radius`
