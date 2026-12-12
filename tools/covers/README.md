# Post covers

`python covers.py [name ...]` renders 1200x630 covers (plus 800w thumbs) to `out2/` with headless Chrome at 2x.
Each cover is its own print material (Hallmark themes riso, blueprint, brutal, sport), built from a real
artifact in the post, with real marks from `icons/` (Simple Icons 16.39.0, CC0; project logos from their repos).
Rules: no glow, no gradients, no drawn app windows, no tracked-caps eyebrows, no status dots, every figure from
the post. Upload the webp files to a `ScriptXeno/<post-file-slug>-images` repo and reference them via jsDelivr.
Add a new function (or cover_<name>.py) per post. One post, one design: check and update THEMES.md, and research current references (Pinterest, real magazine covers) first; use them for direction only, never copy.
