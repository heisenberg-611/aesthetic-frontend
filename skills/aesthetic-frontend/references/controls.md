# Controls

Example: `style=riso density=2 boldness=4 motion=1 theme=light accent=#0a7c5a plan=ask`

| Control | Values (default) |
|---|---|
| `style` | an id from `style-index.md` |
| `mix` | `base+accent`, e.g. `swiss+riso` |
| `density` | 1-5 (3) |
| `boldness` | 1-5 (3) |
| `motion` | 0-3 (1) |
| `theme` | native, light, dark, both (native) |
| `corners` | style, sharp 0px, soft 8px, round 20px (style) |
| `accent` | hex color (style's own) |
| `fonts` | `"Display/Body"` (style's own) |
| `mode` | build, restyle, audit, variants (build) |
| `plan` | ask, go (go) |

## Density
| | 1 airy | 2 | 3 | 4 | 5 packed |
|---|---|---|---|---|---|
| Body px | 18 | 17 | 16 | 15 | 14 |
| Section gap px | 128 | 96 | 64 | 40 | 24 |
| Row height px | 64 | 56 | 48 | 40 | 32 |

Touch screens keep 44px targets at every density.

## Boldness
1: conventional layout, type ratio 1.2. 2: one small departure. 3: one signature element, ratio 1.25. 4: asymmetric layout, ratio 1.4, oversized headline. 5: the signature element drives the whole layout, ratio 1.6. Forms, checkout and settings stay at 3 or below.

## Motion
0: none. 1: feedback on user actions only. 2: adds one orchestrated page-load or reveal. 3: scroll or cursor driven, for showcases; never block input or hijack scroll.

## Theme
To derive the opposite theme, swap background and text lightness while keeping hue, lift surfaces by lightness rather than shadow, and recheck every pair with `slop_check.py`.

## Accent
Choose `--on-accent` (black or white) by contrast. If the accent fails on the background, use it as a fill only.
