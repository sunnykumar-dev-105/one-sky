# One Sky
Sunny Kumar · Personal project

What does a changing climate mean for one place and one lifetime? Witness connects local weather history to a birth year. Your World lets people compose a landscape and explore tradeoffs among energy, food, mobility, land, home and waste. Commons shows those decisions together in a shared atmosphere. Scores illustrate tradeoffs and are not a verified carbon inventory.

## Run
Extract the complete folder. With Python 3 installed, double-click Start-Windows.cmd or run **python start.py** here. Open http://127.0.0.1:8765/ and keep the terminal open. Stop with Ctrl+C. Any static HTTP server also works. The live services require internet. Use HTTPS for camera and location outside localhost.

## Architecture
Three independent HTML documents use native browser JS, CSS, SVG and Canvas. There is no build stage. Relative paths work at both a domain root and a GitHub Pages project subdirectory. The original design, interactive scripts and post-export fixes were combined into these documents. Four postcard assets are bundled. Google Fonts and the optional Weave link remain external.

- index.html → your-world/ with city, place, lat, lng and birth_year. Local storage also retains witness signals. Open-Meteo provides geocoding, historical and projected weather. The baseline ends in 2025 as in the original.
- your-world/index.html → POST world_patches → commons/?id=... after the server returns a row ID. NOAA provides optional background CO2 data. A same-browser snapshot supports Edit my draft. Sealing again creates a new world.
- commons/index.html → world_patches, patch_gifts, world_fragments and the world-fragments storage bucket. Refreshes every 15 seconds while visible. Recent lists are capped at 160 patches, 250 gifts, 180 fragments. Counts describe this window.
- network.js bounds network waits. After a write timeout, check Commons before resubmitting, since a server may have accepted the request.

## Release checks
The original public Supabase key and endpoints are active. This is the existing project, not a sandbox. Actual submissions can be public. No administrator credentials, database migrations or service roles are included. Use a staging copy for write tests. Check row-level permissions, upload file policies, abuse controls, image rights and moderation before public launch. Coordinates and birth year may appear in query strings, history and public records. Prefer city-level location and age bands for a wider release. A URL ID is a visual selection, not proof of ownership. Existing data was not migrated.

Run **python -m pip install playwright**, **python -m playwright install chromium**, then **python tests/check.py**. This test intercepts all external traffic and checks browser logic with synthetic data. It programmatically activates some controls and does not certify touch accessibility, physical camera capture, live writes or browser compatibility beyond Chromium.

## GitHub Pages
For a dedicated Sky1 repository put the contents of this folder at the repository root. For an existing Pages repository put the Sky1 folder in its published directory. Serve index.html, network.js, assets/, your-world/, commons/ and .nojekyll together. Keep the folder names and trailing slashes. No SPA rewrite is needed. Verify both return paths after deployment. Drafts are local to each browser and origin.
