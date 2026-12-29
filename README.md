# Sandip · Global Journey Atlas — Advanced Edition

A privacy-first, browser-based 3D travel-history explorer for Google Timeline JSON exports.

## Highlights

- Interactive 3D Earth with Blue Marble day texture and night-lights texture.
- Auto day/night texture mode based on the device's local time.
- Thin, softly coloured route paths; colour modes for month, weekday, day/night and travel mode.
- Timeline visit markers and frequent-place labels when those names exist in the source data.
- Full-history timeline slider, month filtering, progressive playback and search.
- Monthly journey-activity chart, visit/route/GPS counters and local clock.
- Export the currently filtered visits and route coordinates as CSV.
- Responsive liquid-glass / glassmorphism interface with Python-generated space and grain artwork.
- Import Google Timeline JSON locally in the browser; the file is not uploaded by this app.

## Run locally

Open `index.html` in a modern browser while connected to the internet. The 3D globe library and Earth texture images are loaded from public CDNs. For best results, use a local static server rather than opening the file directly:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000`.

## GitHub Pages

1. Upload the contents of this folder to the root of a GitHub repository.
2. Open **Settings → Pages**.
3. Select **Deploy from a branch**, branch `main`, folder `/ (root)`, and save.

## Generate the graphics again

The background space artwork and glass grain are generated with Python and Pillow:

```bash
python -m pip install -r requirements.txt
python tools/generate_graphics.py
```

## Import your Timeline

Choose **Import Google Timeline** and select your own `Timeline.json` export. Supported input includes the Google Timeline `semanticSegments` format and the app's normalized `{ visits, routes }` format. Data is processed in the current browser tab.

## Privacy

Do not commit your original Timeline JSON to a public repository. It can reveal home, school/work, routines and travel history. The repository intentionally includes only synthetic sample data. Place names are shown only when present in the source; otherwise use the provided Google Maps lookup link to verify them.

## Dependencies

- Globe.gl (loaded from unpkg CDN)
- Three.js / three-globe (via Globe.gl)
- Earth imagery from the three-globe public example assets
- Python Pillow (only for regenerating local decorative PNG assets)

MIT License — see `LICENSE`.


## Reference-inspired visual upgrade
- Central interactive 3D Earth with four restrained floating glass HUD cards.
- Thin, low-intensity route lines with existing month / weekday / day-night / travel-mode colour modes.
- Responsive HUD placement for desktop and mobile.
- Timeline JSON remains a local browser import; do not publish private location history.

The globe and map textures load from public CDN URLs and require an internet connection.

## Cinematic visual pass (reference-inspired)
- Neon cyan / violet / amber orbital rings around the globe.
- Fine route strokes and endpoint stop markers; recorded place names are shown when the Timeline contains a matching named visit.
- Cinematic colour grading, CSS emissive-style bloom, layered atmospheric fog, animated rain streaks, and a reflective-floor visual treatment.
- Earth day/night imagery plus topology bump texture and tuned specular highlights.

**Rendering note:** this project uses Globe.gl's built-in Three.js globe renderer. The fog, bloom, rain and floor reflection are lightweight visual treatments, not a physically simulated volumetric renderer or true planar-reflection pass. Earth material uses the available diffuse/bump imagery and specular tuning rather than a full metallic-roughness PBR shader. This keeps the project practical for GitHub Pages and mobile browsers.
