# Hi-Fi Cassette

Best for: audio apps, playlists, podcasts, analog hardware, creative studios.

## Tokens
```css
:root {
  --bg: #ebe2ce;
  --surface: #faf6eb;
  --text: #1c1917;
  --muted: #524a42;
  --border: #1c1917;
  --control-border: #443d36;
  --accent: #c93b1b;
  --on-accent: #ffffff;
  --font-display: "Oswald", system-ui, sans-serif;
  --font-body: "IBM Plex Mono", monospace;
  --radius: 3px;
  --shadow: 4px 4px 0 #1c1917;
  --motion: 120ms ease-out;
}
```

## Layout
J-card index stripes, clear side-A/side-B tracklist rows, ruled metadata blocks with cassette label proportions.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border:2px solid #1c1917;border-top:14px solid #c93b1b;box-shadow:0 -5px 0 #e08e26 inset}.title{letter-spacing:.01em;font-weight:700}
```

## Avoid
Faux skeuomorphic tape reels covering content, muddy low-contrast beige text.

## Slop trap
Adding a subtle paper texture to a standard rounded Tailwind card grid.
