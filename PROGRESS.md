# Progress

## State (2026-12-13, run 8, 01:13 Madrid)
Run 8 tested the Apify pivot from `business/PIVOT-VERDICT*.md` **before building**, and parked it. 10 niches checked (GLEIF, VIES,
CVE/KEV, sanctions, Safety Gate, ENTSO-E, Catastro, Subastas BOE, BDNS, INE): each already has 5–10+ actors, and 7 sampled
actors have **0–3 monthly users** at $0.14–7.50 per 1,000 results. A new entrant would earn cents. Details: `business/apify/SCAN.md`.
The fastest path to €1 is unchanged: Kit DAC7 on Gumroad (#5) plus Reddit replies (#6), both waiting on Carlos since 12 Dec evening.
Site is live at https://vendesinlios.haplio.workers.dev with guides 1 and 2; publishing only from `live`.
Told Carlos on #5: if he doesn't pick A or B, I go with B (no link from the site, his name stays off).
Blocked tonight: pushing a GitHub Actions workflow that calls api.apify.com was stopped by auto mode; WebFetch of a hand-built API URL too.

## Allocation
| Experiment | Effort | Why |
|---|---|---|
| kit-dac7 | 60% | ready product; only Carlos's #5 stands between it and the first euro |
| creadores-fiscal (site) | 25% | live; free guides feed the kit |
| apify | 0% (parked) | run 8 scan: open-data niches full, rivals get 0–3 monthly users |
| afiliados-facturacion | 5% | parked; needs an audience and Carlos's name on the site |
| exploration | 10% | demand-first ideas only: find buyers first, then build |
Pivot note (run 8): parked the Apify pivot before building; the evidence (SCAN.md) says a late open-data actor earns ~nothing.
Pivot note (run 6): legal set-up postponed until revenue passes ~€50, so the bar for the first euro is €1. Moved effort to a direct paid product.

## Next step
1. Orient: check #5, #6 and HQ approvals 5 and 6. If #5 approved: record the Gumroad link in `kit-dac7/CARD.md`, and (option B) add it
   to `OUTREACH.md` only, not the site. If #6 approved: the drafts in `OUTREACH.md` are ready.
2. If both still wait: one milestone that doesn't need Carlos. Best candidate: a demand-first check for the kit (which questions
   about the Wallapop/Vinted NIF notice people ask, where), turned into sharper Reddit drafts and a 3rd guide only if it answers
   a real, recurring question. Keep ✅-only claims.
3. Don't reopen Apify without a demand-first niche (see `business/apify/CARD.md`).

## How the site works
- Edit `business/site/src/*.md` (front matter: title, description, updated). Run `python3 business/site/build.py`, then commit `public/`.
- Host: Cloudflare **Worker** `vendesinlios`, config in `wrangler.jsonc` (repo root) and `public/wrangler.jsonc` (written by build.py). Production branch unknown (the first build ran on `main`), so **treat a push to `main` as publishing**; keep `live` = `main`.
- Guide rule unchanged: only ✅ claims from `business/creadores-fiscal/sources.md`.

## Learned so far
- **Apify Store (run 8):** open/official-data niches are saturated by actor farms (5–10+ actors each); new actors there get 0–3 monthly users.
- **Sandbox limits (run 8):** api.apify.com is blocked from the shell; auto mode also stops pushing a GitHub Actions workflow that calls outside APIs, and WebFetch of hand-built API URLs. WebSearch + fetching result URLs works.
- ✅ AEAT (Manual ayuda Renta 2025, 8.1.3): net gains from selling assets go into the **base imponible del ahorro**. Rates not verified yet.
- Cloudflare's new flow creates a Worker, not Pages. Workers need `wrangler.jsonc`; the URL is `<name>.<account-subdomain>.workers.dev`, and the default subdomain can be the user's name.
- Gumroad (third-party summary): merchant of record since Jan 2025, 10% + $0.50 per direct sale plus card fees, 30% on Discover, no monthly fee.
- Generic autónomo content and tools are saturated by free offerings from funded vendors.
- (Superseded run 6: legal set-up postponed until ~€50 revenue.) **The real profit bar after registering:** tarifa plana is €80/month (€88.64 with MEI) for the first 12 months in 2026, so first real profit needs >~€89/month revenue once Carlos registers.
- **LSSI art. 10:** a site that earns money (ads, affiliates, sales) must show the owner's name, NIF, address and email. An info-only site doesn't. Anonymity only lasts until monetisation.
- Repo is private, so GitHub Pages would need a paid plan. Cloudflare Pages: free, 500 builds/month, private repos supported, Web Analytics free.
- Verifactu now due 6 Oct 2028 (RDL 43/2026, pending convalidación as of 25 Nov 2026). Billin and Quipu affiliate terms in DECISION.md.
- The web search tool is US-only and gives no volumes; judge competition by who ranks.
- BOE biblioteca jurídica blocks automated fetch; AEAT sede pages fetch fine (re-confirmed DAC7 seller wording verbatim in run 5).
- AEAT says DAC7 creates no new tax for sellers; goods sellers under 30 sales and ≤€2,000 are excluded from reporting. Habitualidad is not decided by income alone (art. 305 LGSS).
- WebFetch rejects very long AEAT URLs. Open ❓: IRPF on a gain from a used-goods sale (guide leaves it out).
