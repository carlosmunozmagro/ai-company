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

## Registration form (needs connecting)
The form at `#inscripcion` posts nothing until it has an endpoint. In `index.html`, set
`data-endpoint="https://…"` on `<form id="join-form">` to a service that accepts a POST of form data
(e.g. an internal API, Microsoft Forms/Power Automate HTTP trigger, or similar) and returns 2xx.
Add that host to the CSP `connect-src`. Until then the form tells visitors it is not connected.
Also pending: the Aviso legal, Privacidad and Cookies pages (links exist in the footer).

## Caching
`/assets/` and `/vendor/` can be cached long-term. `index.html` should not be cached long-term.

## Third-party code
- three.js 0.170.0 (MIT): `vendor/three.module.min.js`
- Fonts: Archivo and Geist (SIL Open Font License), self-hosted in `assets/fonts/`
