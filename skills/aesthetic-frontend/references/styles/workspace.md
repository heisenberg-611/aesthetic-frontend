# Precision Workspace

Best for: B2B SaaS, CRMs, client portals, operations and project workspaces.

## Tokens
```css
:root {
  --bg: #fafafa;
  --surface: #ffffff;
  --text: #18181b;
  --muted: #52525b;
  --border: #e4e4e7;
  --control-border: #71717a;
  --accent: #0e7490;
  --on-accent: #ffffff;
  --font-display: "Plus Jakarta Sans", system-ui, sans-serif;
  --font-body: "DM Sans", system-ui, sans-serif;
  --radius: 6px;
  --shadow: 0 1px 2px rgb(24 24 27 / .05);
  --motion: 120ms cubic-bezier(.2,0,0,1);
}
```

## Layout
Compact command bar, crisp table/list rows with clear hover states, single primary action per view, zero decorative chrome.

## Signature CSS
Adapt these to the real components (`.page`, `.panel`, `.title`, `.button`, `.row`).
```css
.panel{border:1px solid #d4d4d8}.title{font-weight:700;letter-spacing:-.025em}.button{border-radius:6px}
```

## Avoid
Purple-indigo accents, Inter font defaults, floating glass modals, marketing filler.

## Slop trap
Cloned Linear dark-mode hero with glowing purple gradients.
