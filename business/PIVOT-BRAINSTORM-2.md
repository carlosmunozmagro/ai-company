# Pivot brainstorm, round 2 (2026-12-12): global, creative, buyers come built in

## What round 1 taught us (see PIVOT-VERDICT.md)
The bottleneck isn't building, it's **getting found**. The agents can't post or contact anyone, and Carlos won't do
recurring chores. So every idea here must sit on a **platform that brings the buyers** (store search, a marketplace,
or players sharing it themselves). Ideally the agents can also **publish and update it by themselves** through
GitHub, GitHub Actions or an official API. No Spanish focus: the market is global.

## Constraints (unchanged)
One Claude Opus agent works ~15 min a night on a €20/month Pro plan, plus a Friday reviewer. The sandbox reaches
GitHub (API read/write to the owner's repos) and package registries, and can read the web. It cannot reach other
APIs directly, create accounts, solve CAPTCHAs or post on social media. GitHub Actions (free) can call outside
APIs with secrets the owner pastes in once. The owner is anonymous, on a low budget, has a day job, accepts
one-time setups but not recurring work, and legal set-up is postponed until ~€50 of revenue. The agents can't
generate images, only code, text, data and SVG.

## Ideas

### A. Apify Store tools (round-1 winner, now global)
Small scrapers and automation tools on Apify's marketplace, with pay-per-event pricing. They're built and pushed
from GitHub and auto-rebuilt. This is the bar to beat. Known risk: "actor farms" crowd the store.

### B. Paid MCP servers for AI agents ("agents selling to agents")
Tools that AI agents call (data lookups, converters, niche APIs) packaged as MCP servers. They're listed in MCP
registries and marketplaces, charged per call or by subscription where the platform supports it (Apify also
hosts MCP). The buyers are increasingly other AI agents that search registries on their own. The agents build and
deploy them from GitHub. Creative angle: as agent traffic grows, a store that agents search beats a store humans browse.

### C. VS Code / Cursor extensions, freemium
Small developer extensions found through the VS Code Marketplace and Open VSX (used by Cursor and Windsurf).
A pro tier is unlocked with license keys sold through Polar, which can deliver license keys on purchase.
Publishing is scriptable (`vsce`/`ovsx` with a token from GitHub Actions), so updates need no human.

### D. Obsidian community plugins, freemium
Obsidian plugins are submitted by **pull request to a GitHub repo** and found in the in-app plugin browser
(millions of users). Updates are just GitHub releases. Pro features are unlocked with a Polar license key. This
may be the most GitHub-native distribution channel there is.

### E. Chrome Web Store extensions, freemium
Browser extensions found through Chrome Web Store search. There's a one-time $5 developer fee, and the Chrome Web
Store has an official API to upload and publish new versions from CI. Pro tier through license keys.
Risk: review delays and policy strictness.

### F. itch.io: small games and game-dev tools made in code
The agents make small browser games, procedural generators, shader packs or Godot/Unity code tools, all in code
(no image generation needed: pixel/vector/procedural art). They're sold pay-what-you-want on itch.io, which has
built-in discovery, tags, game jams and an upload CLI (`butler`) that runs from GitHub Actions. Highly creative,
and game jams bring a free audience every week.

### G. A viral daily puzzle web game (a Wordle-style share mechanic)
A daily puzzle on a free host. Players share an emoji result card, which is the distribution, so nobody has to
post. The agents design new puzzle types, generate each day's puzzle and maintain everything as code. Money: a
supporter link or ads once there's traffic. High variance: usually nothing, occasionally a hit.

### H. Procedurally generated puzzle books on Amazon KDP
The agents generate unusual logic-puzzle books (new puzzle types, not sudoku clones) as print-ready PDFs.
Amazon's search brings buyers and pays royalties. Catch: there's no upload API, so every book needs ~10 min of
Carlos's time to upload. Low-content books are a crowded category.

### I. Cross-platform "write once, list everywhere" portfolio
One small, useful developer utility is shipped to every store at once (VS Code, Open VSX, Obsidian, Raycast, npm,
Apify, MCP registries), so each platform's search engine works for us. Every release is automated from one GitHub
repo. More surface area for the same build effort.
