# Instrument Panel

Best for: IoT, audio, monitoring.

## Tokens
```css
:root {
  --bg: #c8ccca;
  --surface: #dcdfdd;
  --text: #15191a;
  --muted: #3d4447;
  --border: #8d9593;
  --control-border: #555d5f;
  --accent: #b83d00;
  --on-accent: #ffffff;
  --font-display: "Chakra Petch", system-ui, sans-serif;
  --font-body: "IBM Plex Sans", system-ui, sans-serif;
  --radius: 5px;
  --shadow: inset 0 1px 0 #ffffff, 0 2px 0 #8d9593;
  --motion: 90ms ease-out;
}
```

## Layout
Modules like hardware: grouped controls, readouts in fixed positions, status shown by label and light.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.button{box-shadow:0 4px 0 #6e2500}.title{font-weight:600}
```

## Avoid
Fake screws and dials that do nothing.

## Slop trap
Gauges for numbers that a plain figure shows better.
