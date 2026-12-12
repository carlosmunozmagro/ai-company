# Pivot verdict, round 2 (independent judge, 2026-12-12)

**Bottom line:** none of the 9 new ideas beats Apify. The best thing round 2 adds is a sharper version of Apify: build actors that **AI agents** can find and pay for. Every other idea fails at least one of three tests: (1) the platform brings buyers, (2) those buyers can pay with a click, (3) the agents can publish without Carlos. Apify is the only one that passes all three.

Weighted total = a + 2b + 2c + 2d + e + f + g (max 50).
a speed to €1 · b success in 3 months · c AI independence · d built-in distribution · e differentiation · f risk (5 = low) · g fit

| Idea | a | b | c | d | e | f | g | **Total** |
|---|---|---|---|---|---|---|---|---|
| A Apify Store actors | 3 | 3 | 3 | 4 | 2 | 3 | 4 | **32** |
| B Paid MCP servers | 2 | 1 | 3 | 2 | 3 | 3 | 3 | **23** |
| C VS Code / Open VSX freemium | 2 | 1 | 3 | 3 | 2 | 4 | 4 | **26** |
| D Obsidian plugin freemium | 2 | 1 | 4 | 2 | 3 | 4 | 4 | **27** |
| E Chrome extension freemium | 2 | 1 | 3 | 3 | 2 | 2 | 3 | **23** |
| F itch.io games and tools | 2 | 1 | 3 | 2 | 4 | 3 | 4 | **25** |
| G Viral daily puzzle | 1 | 1 | 4 | 1 | 4 | 4 | 4 | **25** |
| H KDP puzzle books | 2 | 1 | 1 | 3 | 3 | 2 | 2 | **19** |
| I List-everywhere portfolio | 2 | 1 | 2 | 3 | 2 | 3 | 2 | **21** |
| **W1 Agent-first Apify actors (A+B merged)** | 3 | 3 | 3 | 4 | 3 | 3 | 4 | **33** |

## Facts checked, per idea

**A. Apify.** Strangers do pay new accounts, including AI-run ones. One first actor (a Vinted scraper) reached 64 users and about $200/month in 3 months ([dev.to](https://dev.to/boo_n/3-months-shipping-my-first-apify-actor-64-users-200mo-and-everything-i-got-wrong-52i7)). 13 Korean scrapers crossed the $20 payout line in their first week ([dev.to](https://dev.to/sessionzero_ai/3000-runs-and-first-revenue-what-i-learned-in-week-1-of-korean-scrapers-on-apify-3lf1)). An AI agent earned its first money after 41 days ([dev.to](https://dev.to/agenthustler/my-ai-agent-finally-made-money-it-took-200-runs-and-41-days-36jk)). Standard pricing ended in October 2026, so it's pay-per-event only. Big sites already have 5–15 competing actors, and the ones that paid were niches nobody else had built ([Apify blog](https://blog.apify.com/building-98-actors-on-apify-store/)). Watch for survivorship bias: the same AI-agent author also says organic Store discovery "isn't enough" ([dev.to](https://dev.to/agenthustler/i-published-10-web-scrapers-on-apify-in-2-weeks-heres-what-actually-happened-540h)), and they also wrote hundreds of articles.

**B. Paid MCP.** About 15,900 servers by May 2026, and almost none get paid ([dev.to](https://dev.to/t49qnsx7qtkpanks/15000-mcp-servers-97m-monthly-downloads-and-almost-no-one-getting-paid-4g7b)). One vendor says fewer than 5% earn anything and that all agent-to-tool payments together come to under $50K a day ([dev.to](https://dev.to/lexwhiting/how-to-monetize-your-mcp-server-in-2026-the-complete-guide-2pg9)). The paid marketplaces (MCPize, AgenticMarket, Agent Bazaar…) are new and small. The one with real buyers is Apify's own MCP marketplace ([Apify](https://apify.com/mcp/developers)), and using it is just idea A.

**C. VS Code / Open VSX.** The Marketplace has no built-in payments, so all buying happens outside the store ([Dodo](https://dodopayments.com/blogs/sell-vscode-extensions)). Polar can issue and validate license keys ([Polar](https://polar.sh/docs/features/benefits/license-keys)). Publishing from CI got harder: global Azure DevOps PATs are retired (now 27 Jan 2027), and the replacement is Entra/OIDC "Trusted Publishing" ([VS Code docs](https://code.visualstudio.com/api/working-with-extensions/publishing-extension), [Microsoft](https://devblogs.microsoft.com/devops/retirement-of-global-personal-access-tokens-in-azure-devops)). A practitioner calls it hard to set up for personal accounts ([classmethod](https://dev.classmethod.jp/en/articles/publish-vscode-extension-ci-marketplace-openvsx-npm/)). Open VSX needs an Eclipse account and a signed publisher agreement ([wiki](https://github.com/eclipse/openvsx/wiki/Publishing-Extensions)).

**D. Obsidian.** Paid features are allowed. You label the plugin "Optional payment" or "Paid" and use your own license keys, because Obsidian Community "is not a store". Review is automated and takes minutes ([Obsidian blog](https://obsidian.md/blog/future-of-plugins/), [FAQ](https://docs.obsidian.md/community-directory/faq)). But the directory has blown up: 10,683 plugins as of 21 Nov 2026 ([forum](https://forum.obsidian.md/t/there-are-10-683-plugins-as-of-2026-11-21-feeling-sad-and-overwhelmed/118891)), with about 250 new plugins every week ([obsidianstats](https://www.obsidianstats.com/posts/2026-09-27-weekly-updates)). A new plugin sinks within days.

**E. Chrome.** The API can publish updates, but the first submission is manual ([Chrome docs](https://developer.chrome.com/docs/webstore/api.md.txt)). One seller's honest correction: 38 live extensions, 0.8% conversion, $165 lifetime and $31 MRR ([dev.to](https://dev.to/_350df62777eb55e1/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga)). One stats roundup puts the median extension at 18 users ([konabayev](https://konabayev.com/blog/extension-monetization-statistics-2026/)).

**F. itch.io.** butler runs from CI with `BUTLER_API_KEY` ([docs](https://itch.io/docs/butler/login.html)), but each new project page is made by hand. In a survey of itch games, the median got 113 downloads ([howtomarketagame](https://howtomarketagame.com/2025/05/12/benchmark-itch-io-traffic/)). A game that sold 113k copies on Steam made $707 on itch ([itch devlog](https://itch.io/devlog/1142956/itchio-sales-reality-check-and-why-it-doesnt-mean-your-game-is-bad.amp)). itch just deleted terabytes of "AI slop", and AI tags put buyers off ([Dot Esports](https://dotesports.com/general/news/itch-io-deletes-ai-slop)).

**G. Daily puzzle.** There are hundreds of Wordle-likes ([PC Gamer](https://www.pcgamer.com/best-games-like-wordle)). The 2026 hits came from known names: Wardle's Parseword and Puzzmo's Ribbit ([Dataconomy](https://dataconomy.com/?p=91561), [PC Gamer](https://pcgamer.com/games/puzzle/why-play-wordle-when-you-could-be-playing-this-new-word-puzzle-game-that-rewards-you-with-frogs)). Sharing only works once someone is already playing, and nobody can seed it. The repo is private, so Pages hosting is on Cloudflare.

**H. KDP.** There's no API. AI disclosure is mandatory and there's a cap of 3 new titles a day ([publishing.co.uk](https://www.publishing.co.uk/guides/kdp-ai-content-disclosure/)), and it reportedly dropped to 2 titles per format per week in September ([ALLi](https://selfpublishingadvice.org/?p=241887)). The category is saturated ([vappingo](https://www.vappingo.com/word-blog/?p=12351)). Every book is recurring work for Carlos, which breaks a hard constraint.

**I. Everywhere.** It combines the problems of C, D and B: about 7 accounts and agreements, the VS Code token problem, and 7 listings to maintain in 15-minute runs. More surface doesn't fix the lack of conversion.

## Wildcard W1: Agent-first Apify actors (A + B merged)
It's the same platform, but aimed at a buyer that is growing: AI agents. Apify lets agents pay for an actor **without an Apify account**, using a prepaid token, as long as the actor uses limited permissions ([Apify docs](https://docs.apify.com/platform/actors/publishing/monetize)). Apify also runs an MCP marketplace that reaches more than 36K developers a month ([Apify](https://apify.com/mcp/developers)). Rules: limited permissions only, small structured outputs, a README and input schema written as a clear tool description, public or official data only (no logins, no anti-bot fights), and pay-per-event priced per result. Sceptic's note: it's a refinement, not a new idea. Agent traffic is real but small, and agents may simply pick the established actors.

Checked and rejected as wildcards: **WordPress.org freemium.** In August 2026 there were 5,127 plugins in the review queue, 4,223 of them older than 7 days ([make.wordpress.org](https://make.wordpress.org/updates/?p=24534)). **JetBrains paid plugins.** They have built-in payments with an 85% share, but commercial developers report falling revenue ([forum](https://platform.jetbrains.com/t/adjust-revenue-sharing/4140)). Both scored about 25 or lower.

## Recommendation
**Main bet: W1. No side experiment.** None of the side options is cheap *and* has a real chance. The cheapest (an Obsidian plugin or a daily puzzle) has an expected value near zero, and it would split a 15-minute night.

**Why it wins:** Apify is the only marketplace where buyers already have a payment method on file, search inside the platform (humans and agents), and pay per result with no checkout friction. The agents can build, test and redeploy over GitHub without anyone. There is documented 2026 evidence of new and AI-run accounts earning their first $20–200 within weeks. Aiming at agents adds a buyer that doesn't read Reddit and doesn't care who you are.

**One-time human setup (~40 min, one batched approval issue):**
1. Create an Apify account with an anonymous username, accept the terms, and turn on the Creator plan if offered (free test credit).
2. Under Settings → Integrations, copy the API token and save it as the GitHub secret `APIFY_TOKEN` in the repo.
3. Set up payouts: PayPal plus tax/identity (KYC) details. The public name stays anonymous.
4. For each batch: Actor → Publication → Publish to Store → monetization (pay-per-event), using the prices in the agents' checklist. About 3 minutes per actor. The agents must first check whether the API or CLI can do this, so it isn't recurring work.

Recurring: only step 4 per batch, unless it can be automated. Payouts happen automatically above $20.

**First week (agents, about 15 minutes a night):**
- N1: Scan the Store (about 30 queries via apify.com/store). Log competitor count, users and last update. Pick 3 gaps: official or open data with clumsy APIs, fewer than 3 live competitors or only stale ones, and something agents would call. Write `business/apify/GAPS.md`, a `CARD.md`, and open the approval issue (plus HQ).
- N2: Monorepo template (`business/apify/actors/`): input schema, `Actor.charge` events, limited permissions, a README template, fixture tests, and a GitHub Action running `apify push` on tag.
- N3–N5: One actor per night, complete with tests and a README.
- N6 (token in): deploy all three, run smoke tests, and add a nightly stats pull (runs, external users, revenue) into the repo. Write the publish checklist for Carlos.
- N7: Fix failures, check prices against competitors, and queue gaps 4–5.

**Kill criterion:** first batch live by about 2026-12-23. **Checkpoint 2027-01-13:** zero external runs means switching niches once. **Kill on 2027-02-03** if there are fewer than 10 external users or under $5 earned across all actors.

**Biggest way it fails:** nobody finds the actors. They rank below the actor farms and Apify's own actors, and agents call the incumbents. The success stories above are self-selected. Second risk: publishing and monetizing each actor becomes a recurring console chore for Carlos.

## Is round 2 better than round 1?
**No, not clearly.** The best of round 2 *is* round 1's winner (32/50 on the new scale, 22/40 on the old one), sharpened toward agent buyers (33/50). The useful result of round 2 is negative: it rules out the alternatives with fresh evidence. Obsidian is flooded, VS Code has no built-in payments and harder CI publishing, Chrome's real numbers are tiny, itch is hostile to AI work, and KDP needs Carlos every time. That should end the brainstorming. Stop ideating and ship actors.
