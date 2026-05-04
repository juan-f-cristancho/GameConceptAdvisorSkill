# Steam Tag Data Analysis — Operational Module

> **Status:** Operational tool, not a framework. Used as quantitative grounding for UGI Market Test (Mode 1) and Visual Appeal competitive positioning (Mode 5). PC platform only.

## What this module does

Lets the user run a real quantitative analysis of how a Steam tag has performed over time — how many games released per month under that tag, and how many of those reached different success tiers (measured by positive review count as a proxy for owners and revenue).

Output: a chart per tag showing monthly release volume stacked by tier, plus a hit-rate line over time.

## When to invoke this module

### Invocation rules

- **Mode 1 (Structured validation):** When the UGI Market Test is being run and the platform is confirmed as PC, **proactively offer this analysis** before completing the validation. It directly answers the Market Test questions ("Who are the top competitors? Is the trend growing or dying? Blue ocean or clone-fest?") with real numbers rather than gut estimates.
- **Mode 5 (Appeal-focused review):** When discussing competitive positioning, capsule strategy, or "is this market saturated?", **proactively offer this analysis** if the platform is PC. The data informs whether a tag is over-supplied or under-served.
- **Other modes (2, 3, 4):** Don't launch into it, but mention its existence if the user hits a specific question that this data could answer (e.g. "Is it true that roguelikes are saturated?").

### Hard precondition

This module is for PC games on Steam only. If the target platform is mobile, console-exclusive, VR, or web, do not offer this analysis. Mention briefly that equivalent data analysis exists for some other platforms (Roblox via Rotrends, mobile via Sensor Tower / data.ai) but those require different tooling.

If the platform is unclear, ask the user to confirm before offering.

### Always offer, never auto-execute

This is a multi-step workflow that requires the user to download a 150 MB dataset and run a Python script locally. **Never assume the user wants to do it.** Always present it as an offer:

> "Want to ground this with real Steam data? I can walk you through pulling actual release counts and success rates for the tags you'd compete with. Takes about 15 minutes if you have Python installed."

If the user accepts, proceed with the workflow below. If they decline, continue with the qualitative validation as usual — but mention the analysis is available later if they change their mind.

## The dataset

**Source:** Steam Games Dataset by fronkongames on Kaggle
**Link:** https://www.kaggle.com/datasets/fronkongames/steam-games-dataset
**Format:** JSON (`games.json`), ~150 MB, updated periodically by the author
**Contents:** All Steam apps with metadata: name, release date, tags, positive/negative reviews, estimated owners, price, and more

The user needs a free Kaggle account to download it. Direct them there if they don't have the file.

## The script

The analysis script is bundled with this skill at `scripts/aggregate_steam_tags.py`. When invoking this module, present the script to the user as a downloadable file. Read the script from the skill folder and output it via the file creation tool so the user can save it locally alongside `games.json`.

The script is stdlib-only (no pip install needed) and has two modes:

1. **Discover** — lists the most common tags in the dataset so the user knows what's available
2. **Aggregate** — produces the lightweight CSV that gets uploaded back for charting

## Workflow when user accepts the offer

### Step 1 — Confirm prerequisites

Ask:
- "Do you have Python installed?" (If unsure: `python --version` in terminal)
- "Have you downloaded `games.json` from the Kaggle link?"

If the user has no Python: walk through install (python.org, **must** check "Add Python to PATH" on Windows), or offer to skip and just give them the methodology to apply manually.

### Step 2 — Hand over the script

Output the script (`aggregate_steam_tags.py`) as a downloadable file. Tell the user to save it in the same folder as `games.json`.

### Step 3 — Tag discovery

Tell the user to open a terminal in the folder and run:

```bash
python aggregate_steam_tags.py games.json --discover
```

This lists the top 50 most common tags. Ask the user to share the list back.

### Step 4 — Tag selection

Help the user pick 3-7 tags that match their concept. Apply judgment:
- Avoid generic tags ("Indie", "Action", "Singleplayer") — too broad to be informative
- Prefer subgenres ("Roguelike Deckbuilder", "Soulslike", "Auto Battler") — they reveal the actual competitive landscape
- Include 1-2 broader tags as comparison baselines if useful
- Cover the main hooks (mechanic, theme, art style)

### Step 5 — Run the aggregation

Tell the user to run, with their selected tags:

```bash
python aggregate_steam_tags.py games.json --tags "Tag One" "Tag Two" "Tag Three"
```

Optional flags:
- `--min-year 2020` — exclude older releases (default 2018)
- `--output custom_name.csv` — change output filename

This produces `tag_monthly_aggregates.csv` (typically 5–50 KB).

### Step 6 — Upload and analyze

The user uploads the CSV to chat. Generate one chart per tag using the visualizer:

- **Stacked bar chart**: monthly releases broken down by review tier (use `--monthly` or `--quarterly` depending on data density)
- **Line chart overlay**: hit rate (% of releases reaching >500, >1k, >5k reviews) over time
- **Summary metrics**: total releases, hit rates, year-over-year trend

## Methodology details

### Why positive review count as a success proxy

Steam doesn't expose owner counts publicly. The standard approximation in the indie analytics world (Jake Birkett, Eastshade Studios, Chris Zukowski) is:

```
estimated_owners ≈ total_reviews × 50  (range: 30-100, conservative midpoint: 50)
estimated_revenue ≈ owners × price × 0.38 (after Steam cut + refunds)
```

The script counts only `positive` reviews (not total) because the user's tier proposal was framed in terms of positives, and because positive reviews correlate even more tightly with both visibility and word-of-mouth success than raw total reviews.

### Tier definitions and what they signal

| Tier | Positive reviews | ~Owners | ~Revenue ($10 game) | Signal |
|---|---|---|---|---|
| t1 | <100 | <5 000 | <$50K | Did not break out |
| t2 | 100-499 | 5K-25K | $50K-250K | Modest indie release |
| t3 | 500-999 | 25K-50K | $250K-500K | Solid indie |
| t4 | 1k-4 999 | 50K-250K | $500K-2.5M | Hit indie / known in genre |
| t5 | 5k+ | 250K+ | $2.5M+ | Breakout |

These are rough approximations. The actual revenue depends on price point, regional pricing, sales discounts, and the precise reviews-to-owners ratio for the genre. Treat the tiers as relative ranking, not absolute revenue forecasts.

### Critical limitations to surface to the user

When delivering the analysis, **always mention these caveats** so the user doesn't over-interpret:

1. **Recency bias.** Games released in the last 6–12 months haven't accumulated their final review count. The most recent months will look artificially weak in higher tiers. Don't draw conclusions from the last 2 quarters of data.
2. **Tag inflation over time.** Steam adds new tags over time, and developers tag their games more thoroughly now than in 2018. Long-term release volume trends partially reflect tagging behavior, not just game volume.
3. **Tags are user-generated.** A game's tags reflect what players (and the developer) chose to tag it as. They're not curated. This means tag overlap and inconsistency exist.
4. **Snapshot dataset.** Each version of the Kaggle dataset is a snapshot in time. The author updates it periodically. Note the dataset version date when interpreting results.

## How to interpret the output

### The granularity ladder

A consistent pattern: as tags get more specific, release volume drops but hit rate often rises. Example from a real run:

| Tag | Total releases | Hit rate >500 reviews |
|---|---|---|
| Card Game | 1 999 | 10.3% |
| Deckbuilding | 1 244 | 14.5% |
| Roguelike Deckbuilder | 423 | 20.6% |

This is the core insight from Chris Zukowski and the Design Diary video: subgenre-specific tags often offer better odds than broad genre tags, because the audience knows what they want and competition is thinner.

Use this in conversation: when a user has chosen a broad tag, ask whether a more specific subgenre would position them in a less crowded space with a more committed audience.

### Reading the trend lines

- **Volume rising + hit rate stable or rising** = healthy growing market. Good time to enter.
- **Volume rising + hit rate falling** = oversaturation in progress. Differentiation is essential.
- **Volume falling + hit rate stable or rising** = audience consolidating around fewer well-made entries. Quality bar is high.
- **Volume falling + hit rate falling** = trend dying. Reconsider.

### The "blue ocean" trap

A tag with very low total releases AND very low hit rate is not necessarily an opportunity. It might mean nobody wants this. Use the data alongside the UGI Market Test gut check: if there are no successful competitors, ask why.

## Connecting back to the frameworks

The data analysis is most useful when paired with the qualitative frameworks. After the analysis runs, return to whichever mode triggered it:

- **From Mode 1 (UGI Market Test):** Use the data to answer "blue ocean or clone-fest?" with numbers. Then continue with the other 5 UGI tests.
- **From Mode 5 (Appeal):** Use the data to inform the Capsule Test ("how visually distinct does my game need to be in this market?") and the Hook+Anchor framing ("what's the standard Anchor in this tag, and what's an under-explored Hook?").

Avoid letting the data become the whole conversation. It's one input among several.

## What to do if the user can't or won't run the script

If the user lacks Python skills, time, or appetite for the workflow, offer alternatives:

- **Manual lookup on SteamDB**: `https://steamdb.info/tag/<tag-name>/` shows all games with a tag, sortable by reviews. Less powerful but free and instant.
- **Gamalytic**: paid third-party analytics with tag-level historical breakdowns. Subscription required.
- **VG Insights**: similar to Gamalytic, paid.
- **Carry on with qualitative validation.** Note that the data analysis would have answered specific questions, but proceed with judgment-based assessment.

The data is a sharpening tool, not a requirement. Don't gate validation behind running it.
