# Arcade CRT

Best for: indie games, interactive demos, chiptune, retro dev tools.

## Tokens
```css
:root {
  --bg: #090b12;
  --surface: #121726;
  --text: #eef6ff;
  --muted: #9eb3d6;
  --border: #2a3a66;
  --control-border: #5c7bd1;
  --accent: #00e5ff;
  --on-accent: #04151a;
  --font-display: "Silkscreen", monospace;
  --font-body: "Space Mono", monospace;
  --radius: 0px;
  --shadow: 4px 4px 0 #ff2e88;
  --motion: 80ms steps(2);
}
```

## Layout
High-contrast cabinet marquee header, two-column score/status tables, crisp pixel borders with hard offset shadows.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border:2px solid #00e5ff}.title{color:#ffe600;letter-spacing:.02em}.button{box-shadow:3px 3px 0 #ff2e88}
```

## Avoid
Soft drop shadows, rounded pill cards, unreadable 10px pixel body copy.

## Slop trap
Putting a generic neon purple gradient behind an ordinary SaaS template.
