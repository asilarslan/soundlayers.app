# soundlayers.app

Website for **SoundLayers: AI Audio Editor** (Android, [Google Play com.asilarslan.soundlayers](https://play.google.com/store/apps/details?id=com.asilarslan.soundlayers)).
GitHub Pages, custom domain in `CNAME`; pushing to `main` publishes.

```bash
python3 build.py          # regenerate all pages, sitemap.xml, robots.txt, manifest.json
python3 build.py --ping   # after deploy: submit all URLs to IndexNow
```

- 4 languages: English (`/`), German (`/de/`), Spanish (`/es/`), French (`/fr/`)
- 20 pages per language (`content/pages_<lang>.py`): 8 tools, 7 use cases, 5 guides — spec in `content/PAGES_SPEC.md`
- Free browser tools (`assets/tools.js`, Web Audio API, nothing is uploaded): vocal remover (`/vocal-remover/`, center-channel cancellation) and audio trimmer (`/audio-trimmer/`, trim, fades, normalize, WAV export)
- Images are the app's real Google Play screenshots and crops of them; store links carry a `referrer` with `utm_campaign` per placement
- Privacy policy and terms (`content/legal.py`) are served at `/privacy-policy/` and `/terms-of-use/`
- Styles: `assets/theme.css` (colors) + `assets/base.css` (shared layout), inlined into every page
- Ratings are shown only once there are at least 10 (`MIN_RATINGS`, `content/app.json`)
