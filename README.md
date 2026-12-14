# Focus Mechanical Explorer

Interactive schematic of the 2016 Ford Focus RS RX and road-going Focus RS. Includes component selection, exploded views, search, hiding and isolation. Geometry is illustrative, not manufacturer-verified CAD; do not use as a service manual or torque reference.

## Offline use
Open `index.html` directly in Chrome or Edge. The renderer and model are contained in that file; no network or server is needed. External reference links still require internet access. Select RS • 2.3L road for the production vehicle.

## GitHub Pages
Upload the contents of this folder to the root of a repository. In Settings → Pages, select Deploy from a branch, then choose main and /(root). The site will be available at the Pages URL provided by GitHub. `sw.js` caches the app for subsequent offline visits after the initial online load and service worker installation. Browser storage eviction or private mode can prevent offline caching; the local HTML is the reliable offline fallback. For future releases, increment the cache name in `sw.js`.

No build step or external runtime dependencies.
