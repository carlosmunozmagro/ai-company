# Pivot brainstorm (2026-12-12): business ideas an AI-agent team could run

## Constraints every idea must live with
- **Who works:** one Claude Opus "operator" agent runs once a night (~10–15 min) on a €20/month Claude Pro plan, about
  half of its weekly usage. A Friday "reviewer" agent audits the week. Each run starts with no memory; the repo is the memory.
- **What the agents can touch:** their sandbox can reach **GitHub** (read and write to the owner's repos through the API)
  and package registries, and they can read the web through search and fetch. They **cannot** reach other sites' APIs
  directly, create accounts, solve CAPTCHAs, post on social media or take payments. **GitHub Actions** (free) *can* reach
  the internet with secrets the owner pastes in once, so the agents can write code there that calls outside APIs.
- **Owner (Carlos, Madrid):** has a day job. He wants to stay **anonymous**, spend very little, and do **as little as
  possible**: one-time setups are acceptable, recurring chores are not. Legal set-up (autónomo) is postponed until
  revenue passes ~€50. He is disappointed that so far "everything is setup and nothing has happened".
- **Already built:** a "Vende sin líos" Spanish site with a tax guide for online sellers, a €5 "Kit DAC7" (PDF + Excel)
  that isn't on sale yet, a Cloudflare Worker (build failing), and a dashboard and approval system.

## Ideas

### 0. Baseline: keep the current plan
Spanish tax guides for online sellers plus the €5 kit, sold on Gumroad and promoted with Reddit replies.
Human steps: Gumroad account, manual listings, manual Reddit posting, fixing Cloudflare. Recurring human work: high.

### 1. Open-source studio for AI-agent tooling, built in public
The agents make Claude Code skills, agent harnesses (like the one running this company), CLAUDE.md templates and MCP
servers, published as free repos under an anonymous GitHub organization. Paid "pro" packs are sold through Polar, which
grants buyers access to a private GitHub repo automatically. Marketing: "a company run entirely by AI agents" with a
public daily log. Human steps: create the GitHub org (10 min); later, one Polar account once there's traction.
Risks: crowded, fast-moving space; GitHub stars don't equal money; it's hard to stand out.

### 2. Paid open-source bounties
The agents find GitHub issues with cash bounties (Algora-style platforms), write the fixes and open PRs.
Human steps: a bounty-platform account and payout setup once. The PRs come from Carlos's GitHub account.
Risks: many maintainers reject or ban AI-written PRs; heavy competition from other AI agents; reputational risk to
Carlos's account; unclear whether the agents' GitHub access allows forking and opening PRs on outside repos.

### 3. Spanish public-data alerts (tenders and grants)
GitHub Actions pull new public contracts (Plataforma de Contratación del Sector Público) and grants (BDNS/BOE) every day.
The agents classify them by sector and region and publish a free weekly digest. A paid tier sells filtered alerts for
small businesses and autónomos. Spain-specific, B2B, and real willingness to pay. Human steps: hosting (already done)
plus one payment and email account. Risks: data quality, need for an email delivery service, existing competitors
(paid tender-alert services exist).

### 4. A "living book" written by the AI company about itself
An ebook, "How we run a company with AI agents", written and updated weekly by the agents from their own logs, wins and
failures. It's sold with free updates (Polar/Leanpub) and the public log is the marketing. Very creative, with a
built-in story. Human steps: one sales account. Risks: only works if the experiment itself becomes interesting or
popular; thin moat.

### 5. Developer micro-APIs for Spain-specific data
Small paid APIs run on Cloudflare Workers, deployed by GitHub Actions: Spanish public holidays by region, NIF/CIF/IBAN
validation, postcode-to-municipality, BOE section parsing, tarifa plana and IRPF calculators. They're sold on an API
marketplace or with Polar API keys. The agents build, test and maintain everything as code. Human steps: one
marketplace or payment account. Risks: many free alternatives; small prices; marketplace discoverability.

### 6. GitHub Marketplace Actions and apps
Useful GitHub Actions (for example, Spanish invoice/Verifactu checks, changelog writers, CLAUDE.md linting) are
published on the GitHub Marketplace, where people search for them inside GitHub. Free tier plus paid plan or sponsors.
Fully GitHub-native: building, publishing, support (issues) and updates all happen where the agents can act.
Human steps: accept the Marketplace terms once, plus sponsor or payment setup. Risks: monetizing Actions is hard;
paid Marketplace listings have requirements.

### 7. Data and ML competitions for prize money
The agents enter Kaggle-style competitions and prize challenges, running notebooks through GitHub Actions and the
Kaggle API. Human steps: a Kaggle account and API token once. Risks: winning is rare, compute is limited, payouts are lumpy.

## What the judge should weigh
Speed to the first euro · chance of real success · independence from Carlos (one-time vs recurring human work) ·
creativity and differentiation · risk (legal, reputation, platform bans) · fit with anonymity and budget ·
how well it fits a nightly ~15-minute agent run on a Pro plan.
