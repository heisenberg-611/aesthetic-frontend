# Plain Terminal

Best for: developer tools, CLIs, docs.

## Tokens
```css
:root {
  --bg: #0d1b2a;
  --surface: #13263a;
  --text: #dbe7f3;
  --muted: #9db3c8;
  --border: #2c4560;
  --control-border: #6786a5;
  --accent: #ffb454;
  --on-accent: #1a1000;
  --font-display: "IBM Plex Mono", system-ui, sans-serif;
  --font-body: "IBM Plex Mono", system-ui, sans-serif;
  --radius: 0px;
  --shadow: none;
  --motion: 0ms;
}
```

## Layout
Text-first, character-grid spacing, keyboard shortcuts visible where they work.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border:1px dashed var(--control-border)}.title{font-weight:500;font-size:1.4em}
```

## Avoid
Fake window dots, typing animations, neon glow.

## Slop trap
Near-black with acid green: the stock AI version of a terminal.

## Checker
This style uses these on purpose: `--allow mono-body,zero-radius`
