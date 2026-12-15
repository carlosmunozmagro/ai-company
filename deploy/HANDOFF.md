# Website: hand-off notes for IT

A static website: plain HTML, CSS and JavaScript. No server code, no database, no build step,
no third-party scripts, fonts or trackers (everything is self-hosted).

## Deploy
Upload the contents of this folder (except `_deploy-config/`) to any static host or web server
root. `index.html` is the entry point. HTTPS required.

## Security headers (recommended)
Ready-made configs in `_deploy-config/`:
- `nginx.conf`: nginx / generic web server
- `staticwebapp.config.json`: Azure Static Web Apps (place at site root)
- `_headers`: Netlify / Cloudflare Pages (place at site root)
- AWS CloudFront: create a Response Headers Policy with the same values as `_headers`.

The Content-Security-Policy allows only same-origin resources. `blob:` and `data:` are needed for
video scrubbing and generated images. If you add analytics or a form service, extend the CSP.

## Caching
`/assets/` and `/vendor/` can be cached long-term. `index.html` should not be cached long-term.

## Third-party code
- three.js 0.170.0 (MIT): `vendor/three.module.min.js`
- scrollcraft engine (MIT, Nate Herk): `vendor/scrollcraft.js`, `vendor/scrollcraft.css`
