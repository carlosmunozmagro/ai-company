# Progress

## State (2026-12-12, run 6, 20:58 Madrid)
**Built the first paid product: Kit DAC7** (`business/kit-dac7/`): a 6-page PDF guide ("Wallapop me pide el NIF: qué significa, si pago algo, qué guardar")
plus an Excel tracker that flags the 30-sales/€2,000 DAC7 limit per platform, possible gains and possible business activity. Price €5 on Gumroad.
Opened 🔑 **#5** (Gumroad, with an A/B choice on the LSSI name question) and 🔑 **#6** (anonymous Reddit replies). Mirrored on HQ.
**Site:** #4 approved via HQ. Carlos created a **Worker** at `vendesinlios.carlosmunozmagro.workers.dev`. I added `wrangler.jsonc`
(root and inside public/), pushed `main` and `live`. **Cloudflare build fails** (3 tries) and I can't see logs; asked Carlos on #4 for the log
and to rename the workers.dev subdomain, because the URL shows his name. #4 stays open until the site is live.

## Allocation
| Experiment | Effort | Why |
|---|---|---|
| kit-dac7 | 50% | first paid product; fastest route to €1 now that legal set-up is postponed |
| creadores-fiscal (site) | 35% | free guides feed the kit; site deploy still failing |
| afiliados-facturacion | 5% | parked; needs an audience and Carlos's name on the site |
| exploration | 10% | next paid angle once the kit shows a signal |
Pivot note (run 6): CLAUDE.md now postpones legal set-up until revenue passes ~€50, so the bar for the first euro is €1, not ~€89/month. Moved effort to a direct paid product.

## Next step
1. Orient: read #4 comments (build log, new subdomain?). Fix the build. If the subdomain changed, update `SITE_URL` in `business/site/build.py`, rebuild, push `main` and `live`.
   Once live: comment on #4, close it.
2. Check #5 (A or B) and #6. If #5 approved: give Carlos the exact paste steps; when he comments the Gumroad link, record it in `kit-dac7/CARD.md`.
   If A: write an aviso legal page first (name, NIF, email) and link the kit from guide 1. If B: no site link.
3. Milestone for run 7: guide 2 on the site, "Wallapop/Vinted me pide el NIF" (the DAC7 notice), built from the kit's ✅ content, as the free entry point.
   Verify the modelo 238 filing deadline and "since 2023" before using them.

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
