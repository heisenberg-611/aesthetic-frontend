# Risograph Print

Best for: events, student projects, music.

## Tokens
```css
:root {
  --bg: #f3f1ea;
  --surface: #fbfaf5;
  --text: #1d2a6b;
  --muted: #46508a;
  --border: #1d2a6b;
  --control-border: #1d2a6b;
  --accent: #ff5c8a;
  --on-accent: #14142b;
  --font-display: "Bricolage Grotesque", system-ui, sans-serif;
  --font-body: "Karla", system-ui, sans-serif;
  --radius: 4px;
  --shadow: 6px 6px 0 rgb(0 120 191 / .45);
  --motion: 150ms ease-out;
}
```

## Layout
Two spot inks plus paper. Overlapping shapes and type that looks printed in layers.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.title{font-weight:800;text-shadow:3px 2px 0 rgb(255 92 138 / .55)}
```

## Avoid
Smooth gradients, a third or fourth ink, pink body text.

## Slop trap
Adding grain everywhere while keeping a generic layout.
