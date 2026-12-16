# Magazine Spread

Best for: blogs, journalism, studios.

## Tokens
```css
:root {
  --bg: #ffffff;
  --surface: #f2f4f7;
  --text: #101418;
  --muted: #48525f;
  --border: #c9d0d9;
  --control-border: #6e7886;
  --accent: #1d3fbb;
  --on-accent: #ffffff;
  --font-display: "Newsreader", system-ui, sans-serif;
  --font-body: "Libre Franklin", system-ui, sans-serif;
  --radius: 0px;
  --shadow: none;
  --motion: 200ms ease;
}
```

## Layout
Asymmetric columns with one oversized headline, captions in the margin, 60-70 characters per line.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border-width:6px 0 1px}.title{font-size:2.6em;font-weight:500;line-height:1}
```

## Avoid
Card grids for articles, pill buttons, many similar type sizes.

## Slop trap
Cream paper, serif and terracotta: the stock AI version of editorial.

## Checker
This style uses these on purpose: `--allow zero-radius`
