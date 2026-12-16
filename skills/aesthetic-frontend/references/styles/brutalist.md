# Neo-Brutalist

Best for: launches, creative tools.

## Tokens
```css
:root {
  --bg: #c9e4ff;
  --surface: #ffffff;
  --text: #0a0a0a;
  --muted: #333333;
  --border: #0a0a0a;
  --control-border: #0a0a0a;
  --accent: #ff6a2b;
  --on-accent: #0a0a0a;
  --font-display: "Archivo Black", system-ui, sans-serif;
  --font-body: "Archivo", system-ui, sans-serif;
  --radius: 0px;
  --shadow: 6px 6px 0 #0a0a0a;
  --motion: 70ms linear;
}
```

## Layout
Blocky uneven grid with thick borders. Buttons travel into their shadow when pressed.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border-width:3px}.button{box-shadow:4px 4px 0 #0a0a0a;border-width:3px}
```

## Avoid
Blur, soft grays, tilted content.

## Slop trap
Every block shouting equally, so nothing is primary.

## Checker
This style uses these on purpose: `--allow zero-radius`
