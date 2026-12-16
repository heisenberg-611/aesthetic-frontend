# Glass

Best for: media players, showcases.

## Tokens
```css
:root {
  --bg: #10201f;
  --surface: #243634;
  --text: #f2faf8;
  --muted: #c2d8d4;
  --border: #5f7d79;
  --control-border: #93b5b0;
  --accent: #ffd166;
  --on-accent: #231a02;
  --font-display: "Onest", system-ui, sans-serif;
  --font-body: "Onest", system-ui, sans-serif;
  --radius: 20px;
  --shadow: 0 20px 50px rgb(0 0 0 / .35);
  --motion: 250ms ease-out;
}
```

## Layout
A few large translucent panels over real imagery. Solid fallback where blur is unsupported.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.page{background:radial-gradient(circle at 80% 10%,#c2577b,transparent 45%),radial-gradient(circle at 0 100%,#1f8a70,transparent 55%),#10201f}.panel{background:rgb(255 255 255 / .09);backdrop-filter:blur(16px)}
```

## Avoid
Glass on glass, blur on list rows.

## Slop trap
Purple and blue blobs behind frosted cards.

## Checker
This style uses these on purpose: `--allow gradient,blur`
