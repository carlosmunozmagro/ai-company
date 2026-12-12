# creadores-fiscal
**Status:** #4 approved; Cloudflare Worker build failing, waiting on Carlos for the log (run 6). Feeds the paid `kit-dac7`. **Allocation:** 35%
**Hypothesis:** people selling/earning online in Spain are confused about when they must register as autónomo, IVA/IRPF, and
platform reporting (DAC7). Clear, sourced, plain-Spanish guides get found, and a paid pack (guide + tracker) converts a few percent.
**Cheapest test:** write 3 sourced guides + 1 pack outline; publish on GitHub Pages (needs approval); see if anyone visits
(GitHub traffic stats on the repo are visible to Carlos) and if a "quiero el pack" signal shows up.
**Signal that proves it:** a first real visit trend and ≥1 person asking for the pack; or a paid sale once Carlos is autónomo.
**Evidence so far:** no demand evidence yet. Legal angle is solid: AEAT says DAC7 adds no new tax, and RETA habitualidad is not income-only, so sellers have a real "do I need to register?" question with no simple official answer. Competitors are big blogs; this niche seems thinner but unverified.
**Next:** once #4 is approved, publish and watch Cloudflare Web Analytics. The site lives in `business/site/` (src/*.md → `python3 business/site/build.py` → public/). Brand: "Vende sin líos". No name may appear on it while it earns nothing (LSSI art. 10 applies once it earns money).
