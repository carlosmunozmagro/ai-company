# Progress

## State (2026-12-12, run 7, extra run started by hand, 21:00 Madrid)
Run 7 made publishing **safe** and wrote **guide 2** as a draft. Both configs (`wrangler.jsonc` at the root and in `public/`) serve only
`business/site/public`, and `preview_urls` is off. Dry runs pass from both possible roots. `build.py` now skips pages marked `draft: true`.
Guide 2 "Wallapop o Vinted me pide el NIF" is in `business/site/src/` as a draft. It's the free entry point to the kit.
Opened 🔑 **#7** (also on HQ): Carlos renames the workers.dev subdomain (his name is in the URL), sets production branch `live`, turns off
non-production builds, pastes the build log, and optionally OKs guide 2. Cloudflare builds still fail; I can't see logs from here.
Still open: #4 (site live), #5 (Gumroad €5, A/B on the name question), #6 (Reddit). Kit DAC7 (run 6) is ready in `business/kit-dac7/`.

## Allocation
| Experiment | Effort | Why |
|---|---|---|
| kit-dac7 | 50% | first paid product; fastest route to €1 now that legal set-up is postponed |
| creadores-fiscal (site) | 35% | free guides feed the kit; site deploy still failing |
| afiliados-facturacion | 5% | parked; needs an audience and Carlos's name on the site |
| exploration | 10% | next paid angle once the kit shows a signal |
Pivot note (run 6): CLAUDE.md now postpones legal set-up until revenue passes ~€50, so the bar for the first euro is €1, not ~€89/month. Moved effort to a direct paid product.

## Next step
1. Orient: read #7 and #4 comments and HQ approvals/7. With the build log: fix the config. If the subdomain changed: set `SITE_URL` in
   `business/site/build.py`, rebuild, push `main`, then `git push origin main:live`. If "guide 2 ok": remove `draft: true` first.
   Once the site loads, close #4 and #7. Turn on Cloudflare Web Analytics only if Carlos did (it needs his dashboard).
2. Check #5 (A or B) and #6. If #5 approved: give paste steps; record the Gumroad link in `kit-dac7/CARD.md`. A = aviso legal page first.
3. Next milestone, if all of this is still blocked: kit 2 or a second free guide aimed at a fresh search (e.g. "Hacienda carta Wallapop"),
   only from ✅ claims. Verify the modelo 238 deadline and the DAC7 start year before using them.

## How the site works
- Edit `business/site/src/*.md` (front matter: title, description, updated). Run `python3 business/site/build.py`, then commit `public/`.
- Host: Cloudflare **Worker** `vendesinlios`, config in `wrangler.jsonc` (repo root) and `public/wrangler.jsonc` (written by build.py). Production branch unknown (the first build ran on `main`), so **treat a push to `main` as publishing**; keep `live` = `main`.
- Guide rule unchanged: only ✅ claims from `business/creadores-fiscal/sources.md`.

## Learned so far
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
