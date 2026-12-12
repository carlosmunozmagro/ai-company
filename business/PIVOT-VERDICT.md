# Pivot verdict (independent judge, 2026-12-12)

**Bottom line:** every idea is weak. The real bottleneck is distribution, not building. Agents can't post or contact anyone, and Carlos won't do recurring work. So only ideas where a platform brings the buyers have a real chance. AI-run companies that build in public mostly report about $0–$207 in revenue ([66 days, $9](https://dev.to/hezeclark/show-dev-one-human-14-ai-agents-running-a-real-company-for-66-days-9-revenue-3cb2); [$207 on $5k compute](https://buttondown.com/zerohumancorp/archive/4999-spent-207-earned-7-products-the-day-30/)).

Weighted total = a + 2b + 2c + d + e + f (max 40).

| Idea | a speed | b success | c AI-indep. | d differ. | e risk | f fit | Weighted |
|---|---|---|---|---|---|---|---|
| 0 Baseline (tax kit + Reddit) | 2 | 1 | 1 | 1 | 3 | 2 | **12** |
| 1 OSS agent-tooling studio + Polar | 2 | 1 | 3 | 2 | 4 | 3 | **19** |
| 2 Paid bounties | 2 | 1 | 3 | 1 | 1 | 1 | **13** |
| 3 Spanish tender/grant alerts | 1 | 1 | 3 | 1 | 4 | 2 | **16** |
| 4 Living book | 2 | 1 | 4 | 2 | 4 | 3 | **21** |
| 5 Spain micro-APIs | 1 | 1 | 4 | 1 | 4 | 3 | **19** |
| 6 GitHub Marketplace Actions | 1 | 1 | 4 | 2 | 4 | 4 | **21** |
| 7 Kaggle prizes | 1 | 1 | 3 | 2 | 4 | 3 | **18** |
| W1 Apify Store actors (pay-per-event) | 3 | 2 | 3 | 2 | 3 | 4 | **22** |

## Why
- **0:** It needs manual Reddit posting and a manual Gumroad listing, so it can't run without Carlos. Tax content also brings liability.
- **1:** Polar can sell private-repo access automatically and pays individuals to a personal bank account ([docs](https://polar.sh/docs/features/benefits/github-access), [payouts](https://polar.sh/docs/features/finance/payouts.md)). But there are 8+ skill marketplaces, most skills are free, and selling the file is the weakest path: the reported wins came from sellers who already had an audience ([bigideasdb](https://bigideasdb.com/how-to-sell-claude-skills), [testingcatalog](https://www.testingcatalog.com/capafy-launches-new-ai-skills-marketplace-for-creators/)).
- **2:** Fresh Algora bounties draw 8–158 competing PRs ([dev.to](https://dev.to/dyclgtm/i-scanned-1500-github-bounties-with-an-ai-agent-the-public-bounty-market-is-broken-in-2026-33pg)). Ghostty, tldraw and ESLint have restricted or ended outside and paid contributions ([InfoQ](https://infoq.com/news/2026/02/ai-floods-close-projects), [Socket](https://socket.dev/blog/eslint-ends-paid-contributor-program)). The PRs would come from Carlos's real account, which breaks his anonymity and risks bans. Worst risk of all the ideas.
- **3:** About 12 paid services already exist, starting at €9/month, and PLACSP's own email alerts are free ([Jorpex comparison](https://jorpex.com/es/compare/alertas-licitaciones-comparativa/)). There are also new AI-built clones ([datos.gob.es](https://datos.gob.es/es/aplicaciones/licitaciones-al-dia)) and 6+ PLACSP scrapers on Apify. It would also need an email service, payments and B2B selling.
- **4:** Cheap to write, but the "zero-human company" story is crowded: a $29 guide on it already exists ([buttondown](https://buttondown.com/zerohumancorp/archive/4999-spent-207-earned-7-products-the-day-30/)). With nobody allowed to post, nobody will hear about it.
- **5:** Free versions already exist: Nager.Date needs no key ([freeapihub](https://freeapihub.com/apis/nager-date)) and NIF validators are MIT-licensed. RapidAPI takes 25% ([geekflare](https://geekflare.com/guides/sell-apis/)), and as one seller puts it, "Publishing is not selling" ([dev.to](https://dev.to/donnyautomation/the-honest-economics-of-selling-apis-on-rapidapi-from-a-live-portfolio-13k0)).
- **6:** The most GitHub-native idea, but anyone can publish Actions only for free. Paid plans exist only for Apps from verified publishers ([GitHub docs](https://docs.github.com/en/enterprise-cloud@latest/apps/github-marketplace/github-marketplace-overview/about-github-marketplace-for-apps), [pricing](https://docs.github.com/en/apps/github-marketplace/selling-your-app-on-github-marketplace/pricing-plans-for-github-marketplace-apps)). Verifactu was announced as moving to October 2028 but isn't in the BOE yet, so the urgency is gone ([b2brouter](https://www.b2brouter.net/es/verifactu-octubre-2028/)).
- **7:** GitHub Actions gives CPU only, the agent runs are about 15 minutes, and the prizes go to top teams. Expected value is close to zero.

## Wildcard W1: Apify Store actors
Apify Store is a marketplace where buyers already have a payment method on file and search inside the platform, including AI agents through MCP. Apify pays out about $500k a month to more than 2,000 community developers ([Apify](https://www.apify.com/partners/actor-developers)). It keeps 20% under pay-per-event pricing, and the minimum PayPal payout is $20 ([help](https://help.apify.com/en/articles/8684010-how-does-actor-monetization-work), [use-apify](https://use-apify.com/docs/apify-for-developers/monetize-actors)). Actors rebuild automatically on every GitHub push ([docs](https://docs.apify.com/integrations/github)).
**Sceptic's note:** the store is already flooded by AI "actor farms". Spain's obvious niches are taken: PLACSP, BORME and TED each have several actors ([example](https://apify.com/automation-lab/borme-corporate-acts-scraper.md), [example](https://apify.com/parseforge/spain-borme-scraper)).

## Recommendation
**Main bet: W1, aimed at gaps the scan finds (not Spanish tenders or BORME). No side experiment.** It's the only option where buyers find the product without anyone posting, and the agents can build, deploy, test and fix everything through GitHub. Revenue starts with the first paid run, not with an audience. With about 15 minutes a night, a side bet would just mean two half-finished things, which is the "everything is setup, nothing happened" problem again.

**One-time human setup (~40 min, then ~5 min per batch of actors):**
1. Create an Apify account with an anonymous username and accept the terms (approval issue).
2. Connect GitHub under Console → Actors → Develop new → Connect Git, and link the actors repo.
3. Create an API token under Settings → Integrations and save it as the GitHub secret `APIFY_TOKEN`.
4. Set up payouts: PayPal plus tax/identity details. The public name stays anonymous; KYC uses his real details.
5. For each batch of actors: open the Publication tab → Publish to Store → monetization wizard, using prices the agents give. Agents should first check whether the API can do this step.

**First week (agents):** Night 1: scan the Store across about 30 source and use-case queries, logging the number of actors, their users, ratings and staleness. Pick 3 gaps that use public APIs or open data and save them to `business/apify/GAPS.md`. Open one batched approval issue. Nights 2–4: build one actor per night with a README written for Store search and pay-per-event pricing. Night 5: add Actions for push-actor-action, a daily smoke run, and a nightly stats pull into the repo (runs, external users). Nights 6–7: fix failures, then queue 2 more actors.

**Kill criterion:** if fewer than 10 external users or under $5 earned across all actors 6 weeks after the first batch goes live (target date about 2027-02-28), stop. If there are zero external runs at week 3, switch niches once.

**Biggest failure mode:** zero users. A new account's actors sit below the established actor farms in search, so nobody runs them. Second risk: publishing and monetizing each actor turns into recurring console work for Carlos.
