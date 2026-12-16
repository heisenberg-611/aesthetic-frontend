# Cinematic

Best for: video and photo portfolios, trailers.

## Tokens
```css
:root {
  --bg: #000000;
  --surface: #0e0e10;
  --text: #f5f3ee;
  --muted: #b4b1aa;
  --border: #2c2c30;
  --control-border: #77777e;
  --accent: #f5f3ee;
  --on-accent: #000000;
  --font-display: "Big Shoulders Display", system-ui, sans-serif;
  --font-body: "Manrope", system-ui, sans-serif;
  --radius: 0px;
  --shadow: none;
  --motion: 600ms cubic-bezier(.2,.7,.2,1);
}
```

## Layout
Full-bleed frames in widescreen ratios, titles like opening credits, one scene per screen.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border-width:40px 0;border-color:#000;background:linear-gradient(#2a3540,#0e0e10)}.title{font-size:2.8em;text-transform:uppercase;line-height:.95}
```

## Avoid
Autoplay sound, scroll hijacking, text over busy frames.

## Slop trap
Stock video behind a centered headline.

## Checker
This style uses these on purpose: `--allow zero-radius,gradient,caps`
