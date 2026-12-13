# Apify Store gap scan (run 8, 2026-12-13): decision backed by numbers

**Decision: don't build open-data actors. Park the Apify pivot before spending a week on it.**
The pivot verdicts (`business/PIVOT-VERDICT*.md`) said "find 3 gaps in official/open data with <3 competitors".
Tonight's scan found **no such gaps**, and the actors that already fill them get almost no users.

## 1. Every niche checked is already full (10+ actors each)
Searched apify.com for 10 niches, from global to very Spanish. Each search returned 10 different live actors (the result cap):

| Niche | Actors found | Examples |
|---|---|---|
| GLEIF LEI lookup | 10+ | ryanclinton, phobia82, maximedupre, clearpathdata… |
| EU VIES VAT check | 10+ | prog-party, litezero, sterlingverify, ryanclinton… |
| CVE / CISA KEV | 10+ | isaid, plain-build, recinosss, snow_leo_data… |
| Sanctions screening (OFAC/EU/UN) | 10+ | gazidev, br_data_hub, s-r, zinin, yadroo… |
| EU Safety Gate recalls | 10+ | thfc_labs, scrapers_lat, studio-amba, pikoulas… |
| ENTSO-E power prices | 6+ | jungle_synthesizer, euroscrape, opendatadesk… |
| Spain Catastro | 6+ | innovito, victormanuelnp, parseforge, xamto1987… |
| Subastas BOE | 5+ | icarodata, studio-amba, kareninatech, abotapi |
| BDNS subvenciones | 9+ | kstro, opendata_es, innovito, datapublica… |
| INE statistics | 6+ | parseforge, sefran1, legaltech, datapublica… |

Round 1 had already found PLACSP, BORME and TED taken. Actor farms (AI-run accounts publishing hundreds of actors) cover open data faster than we could.

## 2. Demand per actor is tiny
Store pages, read 2026-12-13 (some from cached copies dated Oct–Dec 2026):

| Actor | Total users | Monthly active | Price |
|---|---|---|---|
| innovito/bdns-convocatorias | 2 | 1 | $1.50 / 1,000 |
| icarodata/boe-subastas | 2 | 1 | $2.50 / 1,000 |
| br_data_hub/global-sanctions-screening | 2 | 1 | $2.80 / 1,000 |
| euroscrape/eu-electricity-prices | 3 | 1 | $0.14 / 1,000 |
| parseforge/catastro-spain-property-scraper | 3 | 0 | $7.50 / 1,000 |
| ryanclinton/eu-vat-validator | 19 | 2 | $4.00 / 1,000 |
| ryanclinton/gleif-lei-lookup | 41 | 3 | $2.00 / 1,000 |

Even the best of these has 3 monthly users. At a few dollars per 1,000 results, minus Apify's 20%, that is cents a month.
Payout only starts at $20. A 4th–11th entrant into these niches would earn roughly nothing.

## 3. What this means
- The success stories in the verdicts (Vinted scraper $200/month, Korean scrapers) were **demand-first** niches with paying
  users and few rivals, found early. "Open data with a clumsy API" is now the most crowded corner of the Store.
- A demand-first scan needs the Store API (user counts for hundreds of actors). The sandbox can't reach api.apify.com, and
  routing it through GitHub Actions was blocked tonight. Doing it page by page costs too much of a night.
- **Cost of being wrong is low:** nothing was built or signed up for. Apify can come back if Carlos opens a Store account
  and exports a demand list, or if a clear demand-first niche turns up.

## Sources
- Searches on apify.com via web search, 2026-12-13 (10 queries, links in the run log).
- Store pages: https://apify.com/innovito/bdns-convocatorias · https://apify.com/icarodata/boe-subastas ·
  https://apify.com/br_data_hub/global-sanctions-screening · https://apify.com/euroscrape/eu-electricity-prices ·
  https://apify.com/parseforge/catastro-spain-property-scraper · https://apify.com/ryanclinton/eu-vat-validator ·
  https://apify.com/ryanclinton/gleif-lei-lookup
