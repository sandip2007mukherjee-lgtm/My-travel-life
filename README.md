# Sandip — 3D Earth Travel Explorer

An interactive 3D globe for visualizing travel visits and route paths. Built with HTML, CSS, JavaScript and [Globe.gl](https://globe.gl/).

## Features
- Rotatable, zoomable 3D Earth
- Visit markers and connecting route arcs
- Route colors by travel mode
- Month filter, search, journey playback and location details
- Import a journey JSON file locally in the browser
- Responsive layout

## Run locally
Open `index.html` in a modern browser. An internet connection is required for the globe library and Earth textures (loaded from unpkg).

## GitHub Pages deployment
1. Create a GitHub repository.
2. Upload `index.html`, `README.md`, `LICENSE`, `.gitignore`, and the `data/` folder.
3. In **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save.
4. Open the Pages URL after deployment.

## Import your own travel history
The Import button accepts a JSON file with this structure:

```json
{
  "visits": [{"id": 1, "lat": 22.57, "lng": 88.36, "start": "2026-01-10T09:00:00+05:30", "end": "2026-01-10T11:00:00+05:30", "day": "2026-01-10", "label": "Place name", "prob": 1}],
  "routes": [{"path": [[22.57, 88.36], [27.33, 88.60]], "day": "2026-02-14", "mode": "IN_CAR", "start": "2026-02-14T06:00:00+05:30", "end": "2026-02-14T10:00:00+05:30"}],
  "frequent": [{"lat": 22.57, "lng": 88.36, "label": "Place name"}],
  "meta": {"gpsPoints": 2, "months": ["2026-01"], "modes": [["IN_CAR", 1]]}
}
```

`data/sample-journey.json` contains synthetic demo locations only. It is not the owner’s real travel history. Use the Import button to load your own correctly formatted data; it stays in the browser tab and is not sent to a server by this app.

## Privacy warning
**Never commit your real Google Timeline export, exact home/work coordinates, or private travel-history JSON to a public repository.** Public GitHub repositories can expose your movements and routines. Keep personal data local or use a private repository and review every file before pushing.

## Dependencies
- Globe.gl from unpkg CDN
- Three.js ecosystem (loaded by Globe.gl)

## License
MIT — see `LICENSE`.
