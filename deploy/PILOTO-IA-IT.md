# Piloto 02 · Evaluación ética para el AI Act: guía para IT

The self-assessment comes from the "Autodiagnóstico RIA" by PONS IP and is adapted to Territorio WAIQ. It is part of the website. It does not need its own hosting.

- **Where it lives:** markup in `site/index.html` (block `<div class="aid" id="aid">`), logic in `site/js/aid.js`, and styles in `site/css/site.css` (section "Round 9").
- **How to open it:**
  - the "Haz la evaluación ahora" button in the *Pilotos tecnológicos* section;
  - any link to `#piloto-ia`;
  - a direct URL: `https://…/#piloto-ia`. You can add a campaign to it: `https://…/?c=webinar-ia#piloto-ia`.
- **Single-file version:** `territorio-waiq.html` includes it automatically (`scripts/build-single.py`).

## 1. Lead capture (optional)

Configure it with attributes on the `#aid` element in `index.html`:

| Attribute | What it is | Default |
| --- | --- | --- |
| `data-webhook` | URL that receives each lead by POST (Make, Zapier, Web-to-Lead, own API) | empty |
| `data-formato` | `json`, or `form` for Web-to-Lead / HubSpot Forms | `json` |
| `data-campana` | Default source when the URL has no `?c=` | `territorio-waiq` |

- **With `data-webhook` empty** (current state): no personal data is requested and nothing is sent. The user sees the result directly.
- **With `data-webhook` set:** before the result, the tool shows a "Tu resultado está listo" step that asks for name, company, email, phone and consent. It then sends:
  - `evento: "resultado"` once, when the user submits that step;
  - `evento: "solicitud_contacto"` if the user then clicks "Solicitar asesoramiento".
- **The payload** has the same structure as the original edition: `lead`, `resultado` (classification, provisional, role, governance level and points, pending measures, summary) and `detalle`. The `origen` field is now `"Evaluación ética para el AI Act · Territorio WAIQ"`.

**Important: the security policy.** The CSP in `deploy/_headers` only allows connections to the site's own domain (`connect-src 'self'`). If the webhook is on another domain, add it there, for example:

```
connect-src 'self' https://hook.eu1.make.com
```

Without that change the browser blocks the request.

## 2. Advice request

The "Solicitar asesoramiento" button:

1. closes the evaluation;
2. takes the user to the site's signup form (`#inscripcion`);
3. pre-fills that form with type *Asesoramiento*, technology *IA*, the company, and a summary of the result.

The form is then sent to the `data-endpoint` of `#join-form`, as usual.

## 3. Measurement

If `window.plausible` exists, the tool emits these events, each with the `campana` property:

- `inicio`
- `pdf`
- `lead`
- `solicitud_contacto`

## 4. Privacy and Legal

- Answers are saved only in the user's browser (`localStorage`, key `waiq_piloto_ia_v1`).
- The consent text in the capture step is marked `[TEXTO PENDIENTE DE VALIDACIÓN POR LEGAL]`. Replace it before turning on the webhook.

## 5. Check before announcing it

1. Open `#piloto-ia`, complete the questionnaire, and check the result.
2. Click "Descargar informe (PDF)" and check that it prints in colour, without the website behind it.
3. If there is a webhook: check that the row or email arrives, and that the browser console shows no CSP error.
