# Sandip · Global Journey Atlas

A browser-local Google Timeline explorer with a 3D globe, visit markers, route paths, place details, filters, playback and CSV export.

## Import
1. Open `index.html` in a modern browser with internet access.
2. Choose **Import Google Timeline**.
3. Select the JSON export from Google Maps Timeline.
4. The app detects supported `semanticSegments`, `timelineObjects`, `rawSignals` and common latitude/longitude arrays. It reports the detected location, route and GPS sample totals.
5. Select a marker or a visit to inspect coordinates, time and available place details.

The JSON is parsed in the browser and is not uploaded by this app. Do not publish your original location-history JSON in a public repository.

## Important limitations
- The globe uses a textured 3D globe renderer; it is not Google's licensed Photorealistic 3D Tiles. Google Earth-style photorealistic buildings/terrain require a Google Maps Platform project, API key, billing and the correct 3D Tiles integration.
- Place names are displayed when present in the Timeline export. Coordinates without a recorded name are labelled as recorded GPS locations; the app does not invent a place name.
- Map textures and the globe library load from public CDNs, so internet access is required.

## GitHub Pages
Upload the contents of this folder to the repository root, then enable GitHub Pages from `main` / `/ (root)`.
