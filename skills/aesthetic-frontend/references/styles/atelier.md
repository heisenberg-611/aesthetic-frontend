# Atelier Luxury

Best for: fashion, jewelry, fine services.

## Tokens
```css
:root {
  --bg: #f1f0f2;
  --surface: #ffffff;
  --text: #161418;
  --muted: #55515a;
  --border: #d6d3d9;
  --control-border: #7a7580;
  --accent: #4b1d3f;
  --on-accent: #ffffff;
  --font-display: "Bodoni Moda", system-ui, sans-serif;
  --font-body: "Tenor Sans", system-ui, sans-serif;
  --radius: 0px;
  --shadow: none;
  --motion: 500ms ease;
}
```

## Layout
Very large imagery, very small navigation, one product or idea at a time.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border-width:0;text-align:center;padding-block:48px}.title{font-size:2.2em;font-weight:400}
```

## Avoid
Gold gradients, crowded grids, urgency banners.

## Slop trap
Thin gray text that nobody can read.

## Checker
This style uses these on purpose: `--allow zero-radius`
