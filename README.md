# Sandip · Global Journey Atlas

A responsive 3D Earth explorer for Google Timeline JSON exports.

## Features
- 3D interactive globe with day and night Earth textures
- Import the original Google Timeline JSON export directly in the browser
- Timeline visits, route paths, frequent-place markers, month filter and playback
- Thin, low-glow route arcs with month / weekday / time / activity colour modes
- Search, visit details and Google Maps links
- Client-side import: the app does not upload the selected Timeline file to a server

## Run locally
Open `index.html` in a modern browser while connected to the internet. Globe.gl and Earth texture assets are loaded from public CDNs.

## GitHub Pages
Upload `index.html`, then go to **Settings → Pages → Deploy from a branch → main → / (root)**.

## Import your history
Click **Import Google Timeline** and select your original Google Timeline JSON export. The app reads `semanticSegments`, including `timelinePath`, `visit`, and `userLocationProfile.frequentPlaces`. The file is processed in the browser tab.

## Place names
Timeline exports may contain coordinates and place IDs without human-readable names. The app does not invent names; use a marker's Google Maps link to identify a coordinate.

## Privacy
Your location history is highly sensitive. Do not commit the original Timeline JSON or any exported personal journey data to a public repository. Import it locally after opening the published page.
