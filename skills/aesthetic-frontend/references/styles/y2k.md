# Y2K Chrome

Best for: music, fashion drops, events.

## Tokens
```css
:root {
  --bg: #b9c8e8;
  --surface: #e9eefb;
  --text: #0f1440;
  --muted: #353d6e;
  --border: #7f8fc0;
  --control-border: #55639c;
  --accent: #3a2bd6;
  --on-accent: #ffffff;
  --font-display: "Michroma", system-ui, sans-serif;
  --font-body: "Exo 2", system-ui, sans-serif;
  --radius: 22px;
  --shadow: inset 0 2px 6px #fff, 0 6px 14px rgb(30 40 120 / .25);
  --motion: 250ms ease;
}
```

## Layout
Glossy capsules, bevels and orbit lines around one hero object.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.page{background:linear-gradient(160deg,#dfe7fb,#8fa5d8 60%,#dfe7fb)}.button{background-image:linear-gradient(#ffffff55,transparent 55%)}.title{font-size:1.4em}
```

## Avoid
Chrome effects on body text, more than one hero object.

## Slop trap
Generic glassmorphism with a star sticker.

## Checker
This style uses these on purpose: `--allow gradient`
