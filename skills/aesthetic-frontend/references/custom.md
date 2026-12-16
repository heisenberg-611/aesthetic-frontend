# Custom style

Use when the user gives a screenshot, URL, stylesheet or their own description.

1. Look at what was given. If a link can't be opened, ask for a screenshot or the CSS. Don't guess from the name.
2. Note: colors and their roles, fonts, type scale, spacing rhythm, corners, borders and shadows, layout structure, motion (only if observable).
3. Write it as tokens using the variable names in the style files, and show the user a short summary before building a large page.
4. Borrow the visual language, not the content: no copied logos, images, text or one-to-one page replicas.
5. Check contrast; if the reference fails it, adjust and say so.

To save a new named style, create `references/styles/<id>.md` with the sections Tokens, Layout, Signature CSS, Avoid and Slop trap, and add a row to `references/style-index.md`.
