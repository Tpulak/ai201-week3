# TakeMeter — planning.md

> Design spec written **before** data collection. Updated as annotation decisions are made.

---

## Community

**Choice:** [r/Games](https://www.reddit.com/r/Games/) — a 3M+ subscriber subreddit focused on informative gaming news and substantive discussion. Unlike r/gaming (memes and screenshots), r/Games explicitly aims for content that *informs or initiates discussion*, not low-effort entertainment.

**Why it's a good fit:** The community's own norms draw a line between thoughtful discourse and low-effort engagement — exactly the kind of distinction TakeMeter should learn. Threads range widely: industry news reactions, release-day megathreads, mechanic deep-dives, and "is this worth buying?" posts. A regular can tell when someone is contributing to the conversation vs. dropping a one-line hot take. That variation makes classification interesting without needing a vague "good vs. bad" scale.

**Summary:** r/Games values discourse quality by community standards. This project classifies posts/comments into **discussion** (reasoned, specific) vs. **reaction** (brief, emotional, unsupported) — a distinction moderators and longtime members implicitly enforce.

---

## Labels

Two mutually exclusive labels. Every post gets exactly one.

### `discussion`

**Definition:** The post develops or invites reasoned discourse by making a specific claim, comparison, or question backed by concrete details about gameplay, design, industry context, or personal experience with enough specificity that another reader could respond to the *argument*, not just the mood.

**Clear examples:**

1. *"Elden Ring's open world works because FromSoft gates difficulty geographically instead of through level numbers — you can stumble into Caelid at hour 5 and the game tells you 'not yet' through sheer damage, which is a smarter approach than Skyrim's invisible level scaling."*

2. *"I've put 40 hours into Palworld and the survival loop actively fights the creature-collecting loop: hunger and base upkeep interrupt exploration every 10 minutes, which makes the game feel like two designs bolted together rather than one cohesive vision."*

**Borderline example (→ `discussion`):** *"Is Baldur's Gate 3 worth it if I bounced off Divinity Original Sin because of the tactical grid?"* — It's a question, not an argument, but it names a specific prior experience and a concrete barrier. Label **discussion** because it invites substantive comparison, not just hype.

---

### `reaction`

**Definition:** The post primarily expresses an immediate feeling, hype, dismissal, or brief opinion without specific evidence, comparison, or developed reasoning — even if the sentiment is popular or arguably correct.

**Clear examples:**

1. *"This trailer looks incredible, day one buy for me."*

2. *"Ubisoft doesn't deserve our money anymore."*

**Borderline example (→ `reaction`):** *"Cyberpunk is actually good now, idk why people still hate on it."* — It asserts a position but offers no specifics (patches, systems, comparisons). The opinion framing dominates. Label **reaction**.

---

## Hard Edge Cases

### Anticipated ambiguous type: one-stat or one-detail posts

**Example:** *"Starfield sold 10 million copies — clearly people enjoy it regardless of the Reddit hate."*

- Could be **discussion** (cites a verifiable sales figure as evidence)
- Could be **reaction** (single cherry-picked stat used to dismiss criticism without engaging the actual complaints)

**Decision rule:** If removing the opinion framing would leave a standalone argument a reader could evaluate (multiple points, explained causation, or comparison), label **discussion**. If the post is essentially an opinion with one decorative fact attached, label **reaction**. The Starfield example is a single stat supporting a dismissive conclusion → **reaction**.

### Other recurring edge cases

| Situation | Rule |
|-----------|------|
| Short post ("W", "L", "Based") | **reaction** — no developed discourse |
| Substantive question with context | **discussion** — invites reasoned reply |
| Sarcasm / irony | Label the *surface discourse structure*, not the sentiment; sarcastic one-liners → **reaction** |
| Quote-tweet style reply agreeing with OP | If only "This." or "Exactly" → **reaction**; if adds new specific reasoning → **discussion** |
| News repost with no added commentary | Skip — don't include in dataset (not classifiable) |

### Difficult examples (filled in during annotation)

1. **"Starfield sold 10 million copies — clearly people enjoy it regardless of the Reddit hate."** — Considered `discussion` ( cites sales data) vs. `reaction` (single stat dismisses criticism). **Decision:** `reaction` — one decorative fact, no engagement with actual complaints.

2. **"Cyberpunk is actually good now, idk why people still hate on it."** — Considered `discussion` (implies patches fixed issues) vs. `reaction` (no patch details, systems, or comparisons). **Decision:** `reaction` — opinion dominates without verifiable reasoning.

3. **"Patch 2.1 fixed the crash on Series X when fast-traveling from the citadel, but the endgame faction rep grind still caps at a pace that assumes daily login streaks."** — Considered `reaction` (opens with patch frustration) vs. `discussion` (two specific, evaluable points about stability and live-service design). **Decision:** `discussion` — multi-point argument a reader can respond to on merits.

---

## Data Collection Plan

### Source

Public posts and **top-level comments** from r/Games:

- Daily/weekly discussion threads
- Game release and review megathreads
- Industry news posts (e.g., acquisitions, delays, showcases)
- "What are you playing?" and recommendation threads

**Collection method:** Manual copy-paste from Reddit into a spreadsheet. No scraping tooling — staying close to the text improves label quality.

**What to exclude:**

- Removed/deleted content
- Posts that are only links with no text body
- Moderator announcements
- Bot comments

### Target distribution (200+ examples)

| Label | Target count | % of dataset |
|-------|-------------|--------------|
| `discussion` | 100 | 50% |
| `reaction` | 100 | 50% |

With 2 labels, aim for **roughly balanced** classes. No label should exceed **70%** (140/200).

### If a label is underrepresented after 200 examples

1. Count labels in the spreadsheet.
2. If either label is below 80 examples (~40%), collect 30–50 more examples **targeting the underrepresented label** by browsing threads where that type is common:
   - **reaction-heavy:** release-day hype threads, trailer posts, award show live threads
   - **discussion-heavy:** "truegaming"-style deep threads in r/Games, mechanic comparison chains, industry analysis posts
3. Re-count before exporting CSV.

### CSV format

Single file: `data/labeled_posts.csv`

| Column | Description |
|--------|-------------|
| `text` | Full post or comment text |
| `label` | `discussion` or `reaction` |
| `notes` | Optional — edge case reasoning, source thread URL |

The Colab notebook splits 70% / 15% / 15% automatically. Do **not** pre-split.

---

## Evaluation Metrics

### Primary metrics

| Metric | Why it matters for this task |
|--------|------------------------------|
| **Overall accuracy** | Easy to interpret baseline comparison number |
| **Per-class precision, recall, F1** | With 2 labels, one class can look good while the other fails; accuracy hides this |
| **Confusion matrix** | Shows directional errors (discussion → reaction vs. reaction → discussion) — critical for understanding which boundary failed |
| **Macro F1** | Single summary that treats both labels equally despite balance |

### Why accuracy alone is insufficient

On a balanced 2-class task, 50% accuracy is random guessing. Even 75% accuracy could mean the model nails **reaction** (easy short posts) but misses every borderline **discussion**. Per-class F1 reveals whether both boundaries were learned.

### Baseline comparison

Zero-shot **Groq llama-3.3-70b-versatile** on the **same locked test set** (15% held out by notebook). Compare:

- Overall accuracy (fine-tuned vs. baseline)
- Per-class F1 for each label
- Whether fine-tuning improves the confused direction in the confusion matrix

---

## Definition of Success

The classifier would be **genuinely useful** in a moderation or thread-quality tool if:

| Criterion | Threshold | Rationale |
|-----------|-----------|-----------|
| Beats baseline | Fine-tuned accuracy ≥ baseline + **10 pp** | Proves fine-tuning learned something task-specific |
| Both classes learned | Per-class F1 ≥ **0.65** for `discussion` AND `reaction` | Usable on both types, not just majority-class guessing |
| Minimum absolute performance | Fine-tuned accuracy ≥ **75%** | Below this, too many borderline posts would be mislabeled in production |
| Parseable baseline | Baseline unparseable responses < **10%** | Otherwise baseline comparison is unfair |

**"Good enough" for deployment:** Fine-tuned model meets all four criteria above, and the dominant confusion direction (from the matrix) is explainable — e.g., "borderline one-stat posts" rather than random noise suggesting inconsistent labels.

**Not success:** Fine-tuned accuracy > 95% on this subjective task — likely means labels are too easy, data leaked, or one class dominates.

---

## AI Tool Plan

### 1. Label stress-testing

**Before annotating 200 examples**, give Cursor/Claude the label definitions and edge-case rules above. Prompt:

> Generate 10 r/Games-style comments that sit on the boundary between `discussion` and `reaction`. Include short posts, one-stat posts, sarcastic posts, and context-dependent questions.

**Action:** Classify each generated post myself. If >2 are genuinely ambiguous with no rule to break the tie, tighten definitions before annotating.

**Status:** Completed — see [`data/label_stress_test.md`](data/label_stress_test.md). All 10 classified cleanly.

### 2. Annotation assistance

**Decision:** Used Cursor to **generate** the full synthetic dataset (200 examples) rather than pre-label scraped Reddit posts. Reviewed borderline rows manually.

**Tracking:** N/A — no pre-label column; dataset was generated with labels included, then spot-checked.

**Disclosure:** Documented in README AI usage section.

### 3. Failure analysis

**After fine-tuning**, pasted 6 misclassified test examples into Cursor.

**Pattern found:** All errors are `reaction → discussion` on medium-length declarative sentences with industry/studio vocabulary (confidence 0.50–0.57).

**Verification:** Confirmed against confusion matrix — 6 off-diagonal errors, all same direction. Included in README evaluation report.

---

## Label Map (for Colab Section 1)

```python
LABEL2ID = {
    "discussion": 0,
    "reaction": 1,
}
ID2LABEL = {v: k for k, v in LABEL2ID.items()}
```

---

## Changelog

| *(today)* | Initial spec — community, labels, edge cases, data plan, metrics, success criteria, AI plan |
| *(today)* | Synthetic dataset generated (200 examples, 50/50 split); 3 hard edge cases documented |
| *(today)* | Training complete — fine-tuned 0.800 vs baseline 0.767; all 6 test errors are reaction→discussion |
