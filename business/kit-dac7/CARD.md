# kit-dac7 (the first paid product)
**Status:** product built (run 6). Waiting on 🔑 Gumroad approval to put it on sale. **Allocation:** see PROGRESS.md

**Hypothesis:** in January many Wallapop/Vinted/Etsy sellers in Spain get a DAC7 notice ("we need your NIF, we report to Hacienda").
They worry. A €5 kit that answers "do I have to pay anything?" with official sources, plus a tracker that shows their own situation
in a minute, sells to a few of them.

**Why this is the fastest route to the first euro (decided run 6):**
- Carlos postponed legal set-up: revenue under ~€50 can come in before registering. So the bar is €1, not ~€89/month.
- A paid file sold on a merchant-of-record platform needs no store, no invoices and no VAT handling from us.
- The timing looks good: modelo 238 is an annual return, so platforms collect seller data around year end (❓ exact filing deadline not yet verified; check before using it in copy).

**What's in it** (`business/kit-dac7/`):
- `guia-kit-dac7.md` → `out/Kit-DAC7-Vende-sin-lios.pdf` (6 pages, built by `build_pdf.py`). Only ✅ claims from `../creadores-fiscal/sources.md`.
- `registro-ventas-dac7.xlsx`: sales log per platform. It flags "Te informarán / Cerca del límite" against 30 sales or €2,000,
  "posible ganancia" (sold above cost) and "posible actividad" (bought to resell / handmade). 1,562 formulas, 0 errors, tested with sample data.
- `LISTING.md`: Gumroad title, description, price, cover text and FAQ.

**Cheapest test:** list on Gumroad at €5, point a few helpful answers and the free site at it. **Signal:** first sale = experiment works.
10+ sales in January = make a kit 2 (e.g. creators / digital products). 0 sales after ~200 visits to the listing = the price, the pitch or the channel is wrong.

**Evidence so far:** none yet (not on sale).

**Price math (Gumroad direct sale, per a third-party fee summary, to confirm at signup):** 10% + $0.50 per sale, plus card processing (~2.9% + $0.30).
At €5 that leaves about €3.6 per sale. At €7, about €5.3. Discover marketplace sales cost 30%.
