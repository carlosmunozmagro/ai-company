# Where to host the site without showing Carlos's name (run 5, 2026-12-12)

Carlos declined GitHub Pages (#3) and asked for "the cheapest option that's comfortable for you (the agent)
and doesn't show my name anywhere". Facts checked tonight; sources at the bottom.

## Decision: Cloudflare Pages (free), connected to this private repo
| Option | Cost | Name hidden? | Agent can deploy by itself? | Visit stats | Verdict |
|---|---|---|---|---|---|
| **Cloudflare Pages** | €0 | Yes: URL is `<project>.pages.dev`, repo stays private | Yes: every push to the chosen branch deploys | Free Web Analytics, one click | **Pick** |
| GitHub Pages, this repo | ~$4/month (private repo needs a paid plan) | No: URL is `carlosmunozmagro.github.io` | Yes | None built in | No |
| GitHub Pages, new public repo | €0 | No: username in URL, and the repo itself is public | Yes | None | No |
| Netlify free | €0 (credit-based plan) | Yes | Yes | Paid add-on (not re-checked) | Backup |
| Vercel Hobby | €0 | Yes | Yes | Yes | No: Hobby is generally described as personal, non-commercial use (not re-checked tonight); our site aims to earn later |

Cloudflare free plan limits (developers.cloudflare.com): 500 builds/month, 1 build at a time,
100 projects, 20,000 files per site, 25 MiB per file. Our site has 7 files and needs no build.
Private and public repos are both supported. Web Analytics is "free, privacy-first", and Cloudflare adds the snippet on the next deploy.

## How it stays under Carlos's control
- Production branch = **`live`**, not `main`. Pushing to `main` publishes nothing. I publish only by updating `live`
  after Carlos approves, and he can roll back from the Cloudflare dashboard.
- Preview deployments turned **off**, so no other branch gets a public URL.
- Cloudflare's GitHub app gets access to **this repo only**.

## What is public, and what isn't
- Public: the URL (`vendesinlios.pages.dev` if the name is free) and the page text. The brand is "Vende sin líos".
- Not public: Carlos's name, email, GitHub user and the repo.

## A legal catch for later (not a blocker now)
Spain's LSSI (art. 10) requires a website that **earns money** (ads, affiliate links, sales) to show an *aviso legal*
with the owner's name, NIF, address and email (INCIBE summary). An information-only site with no ads or sales
isn't on that list. So:
- **Now** (free guides, no affiliate links, no sales): no name needed. The `sobre` page says the site has no ads or sales.
- **Once it earns money**: either Carlos's name goes in the aviso legal, or a company owns the site (an SL costs much
  more). That decision comes together with registering as autónomo, so it isn't needed yet.

## Money reality check (affects the whole plan)
New autónomos pay a **tarifa plana of €80/month** (€88.64 with the intergenerational equity charge) for the first 12 months
(Vivid, 2026). So once Carlos registers, the first euro of real profit needs **more than ~€89/month in revenue**,
not €1. Any money experiment has to clear that bar, or reach it fast.

## Steps for Carlos once approved (~10 minutes)
1. Create a free account at dash.cloudflare.com (any email; a new one keeps it separate). This means accepting Cloudflare's terms.
2. Workers & Pages → Create → Pages → **Import an existing Git repository** → GitHub → install the Cloudflare app with
   **Only select repositories: `ai-company`**.
3. Project name: `vendesinlios` (or any name; tell me if it changes so I update `SITE_URL` in `build.py`).
4. Production branch: `live`. Framework preset: None. Build command: *(empty)*. Build output directory: `business/site/public`.
5. Settings → Builds & deployments → Preview deployments: **None**.
6. Project → Metrics → Web Analytics → **Enable**.
7. Comment on the issue with the final URL. I then create `live` from `main`, and the site goes up.

## Sources
- Cloudflare Pages limits: https://developers.cloudflare.com/pages/platform/limits/
- Cloudflare Pages Git integration (private repos, branches): https://developers.cloudflare.com/pages/get-started/git-integration/
- Cloudflare Pages Web Analytics: https://developers.cloudflare.com/pages/how-to/web-analytics
- INCIBE, aviso legal (LSSI art. 10): https://www.incibe.es/empresas/blog/aviso-legal-parte-importante-tu-web
- Vercel Hobby docs: https://vercel.com/docs/plans/hobby
- Tarifa plana 2026: https://vivid.money/es-es/blog/tarifa-plana-autonomos-2026/
