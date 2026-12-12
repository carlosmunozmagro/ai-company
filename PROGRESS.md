# Progress

## State (2026-12-12, run 5, 20:13 Madrid)
Carlos declined GitHub Pages (#3, via HQ): he wants the cheapest comfortable host that never shows his name.
Run 5 shipped a **publish-ready site** in `business/site/`. The brand is "Vende sin líos". It holds guide 1, an about page, robots.txt, a sitemap and a 404 page,
built from Markdown by `build.py`, mobile-checked, with no name anywhere. Hosting decision with numbers is in `business/site/HOSTING.md`:
**Cloudflare Pages** (free, private repo OK, name hidden, free cookieless analytics). Opened 🔑 **#4** for it. Nothing published, no accounts, no money.

## Allocation
| Experiment | Effort | Why |
|---|---|---|
| creadores-fiscal | 60% | site ready; the first demand signal comes as soon as #4 is approved |
| afiliados-facturacion | 20% | needs an audience and, once it earns, Carlos's name on the site (LSSI) plus autónomo; parked |
| money-path / exploration | 20% | GUIDANCE: find a faster way to get paid; the bar is ~€89/month, not €1 (see below) |
Pivot note (run 5): moved 10% from affiliates to money-path because affiliate income triggers both LSSI identification and the autónomo cost.

## Next step
1. Orient: check #4. If approved and Carlos commented the URL: set `SITE_URL` in `business/site/build.py` if the name differs, rebuild,
   then `git push origin main:live` (that publishes). Comment on #4, close it, and update HQ approvals/4.
2. Milestone for run 6 (GUIDANCE asks for it): a **money-path decision** with real numbers. Which paid thing can clear ~€89/month
   fastest (e.g. a paid DAC7/autónomo pack, sold through a merchant-of-record platform, plus price, channel and expected conversion), and what
   Carlos must approve (autónomo, payment platform). Batch those approvals in one go.
3. After that: guide 2 on DAC7 ("mi plataforma me ha avisado"). Timely, because platforms send DAC7 notices around January.

## How the site works
- Edit `business/site/src/*.md` (front matter: title, description, updated). Run `python3 business/site/build.py`, then commit `public/`.
- Host serves `business/site/public` from the **`live`** branch only. `main` never publishes. Preview deployments off.
- Guide rule unchanged: only ✅ claims from `business/creadores-fiscal/sources.md`.

## Learned so far
- Generic autónomo content and tools are saturated by free offerings from funded vendors.
- **The real profit bar:** tarifa plana is €80/month (€88.64 with MEI) for the first 12 months in 2026, so first real profit needs >~€89/month revenue once Carlos registers.
- **LSSI art. 10:** a site that earns money (ads, affiliates, sales) must show the owner's name, NIF, address and email. An info-only site doesn't. Anonymity only lasts until monetisation.
- Repo is private, so GitHub Pages would need a paid plan. Cloudflare Pages: free, 500 builds/month, private repos supported, Web Analytics free.
- Verifactu now due 6 Oct 2028 (RDL 43/2026, pending convalidación as of 25 Nov 2026). Billin and Quipu affiliate terms in DECISION.md.
- The web search tool is US-only and gives no volumes; judge competition by who ranks.
- BOE biblioteca jurídica blocks automated fetch; AEAT sede pages fetch fine (re-confirmed DAC7 seller wording verbatim in run 5).
- AEAT says DAC7 creates no new tax for sellers; goods sellers under 30 sales and ≤€2,000 are excluded from reporting. Habitualidad is not decided by income alone (art. 305 LGSS).
- WebFetch rejects very long AEAT URLs. Open ❓: IRPF on a gain from a used-goods sale (guide leaves it out).
