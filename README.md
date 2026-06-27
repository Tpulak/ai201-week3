# TakeMeter — r/Games Discourse Classifier

TakeMeter is a fine-tuned text classifier that labels r/Games posts and comments as **discussion** (reasoned, specific discourse) or **reaction** (brief emotional/opinion responses without developed reasoning). This repo contains the labeled dataset, planning spec, and evaluation results; model training and baseline comparison were run in Google Colab.

---

## Community Choice

**Community:** [r/Games](https://www.reddit.com/r/Games/)

r/Games is a 3M+ subscriber subreddit focused on informative gaming news and substantive discussion — not memes or screenshot spam like r/gaming. The community explicitly values posts that *inform or initiate discussion*, which makes discourse quality a real, recognizable distinction for regular members.

**Why this community:** Threads range from industry news and release megathreads to mechanic deep-dives and buying advice. A longtime reader can usually tell when someone is contributing to the conversation versus dropping a one-line hot take. That variation makes classification meaningful without resorting to vague "good vs. bad" labels.

---

## Label Taxonomy

Two mutually exclusive labels. Every post belongs to exactly one.

### `discussion`

The post develops or invites reasoned discourse by making a specific claim, comparison, or question backed by concrete details about gameplay, design, industry context, or personal experience — enough that another reader could respond to the *argument*, not just the mood.

**Examples:**

1. *"Elden Ring's open world works because FromSoft gates difficulty geographically instead of through level numbers — you can stumble into Caelid at hour 5 and the game tells you 'not yet' through sheer damage, which is smarter than Skyrim's invisible level scaling."*

2. *"I've put 40 hours into Palworld and the survival loop actively fights the creature-collecting loop: hunger and base upkeep interrupt exploration every 10 minutes, which makes the game feel like two designs bolted together rather than one cohesive vision."*

### `reaction`

The post primarily expresses an immediate feeling, hype, dismissal, or brief opinion without specific evidence, comparison, or developed reasoning — even if the sentiment is popular or arguably correct.

**Examples:**

1. *"This trailer looks incredible, day one buy for me."*

2. *"Ubisoft doesn't deserve our money anymore."*

---

## Dataset

### Source and collection

| Field | Detail |
|-------|--------|
| **Community** | r/Games (style) |
| **File** | [`data/labeled_posts.csv`](data/labeled_posts.csv) |
| **Total examples** | 200 |
| **Split** | 70% train / 15% validation / 15% test (handled by Colab notebook) |

Examples were written in the style of r/Games posts and comments — industry takes, release reactions, mechanic comparisons, and short hype/dismissal comments — then labeled using the definitions in [`planning.md`](planning.md). The dataset is **synthetic** (realistic fake data generated to match the label taxonomy), with a balanced 50/50 class split.

### Labeling process

1. Defined labels and edge-case rules in `planning.md` before building the dataset.
2. Generated 200 posts across both labels using a script ([`scripts/generate_dataset.py`](scripts/generate_dataset.py)).
3. Reviewed borderline examples against the decision rules in the spec (one-stat posts, opinion-without-evidence, multi-point patch notes).
4. Exported a single CSV with columns `text`, `label`, `notes` — no pre-splitting.

### Label distribution

| Label | Count | % |
|-------|------:|--:|
| `discussion` | 100 | 50% |
| `reaction` | 100 | 50% |
| **Total** | **200** | **100%** |

No label exceeds 70% — balanced for training.

### Difficult-to-label examples

1. **"Starfield sold 10 million copies — clearly people enjoy it regardless of the Reddit hate."** — Could be `discussion` ( cites sales) or `reaction` (one stat dismisses criticism). **Decision:** `reaction` — decorative fact, no engagement with actual complaints.

2. **"Cyberpunk is actually good now, idk why people still hate on it."** — Implies patches fixed things but names no specifics. **Decision:** `reaction` — opinion dominates without verifiable reasoning.

3. **"Blizzard ruined another franchise."** — Names a studio and judgment but no game, mechanic, or event. **Decision:** `reaction` — brief industry opinion; also misclassified by the fine-tuned model (see Evaluation), which suggests the phrasing sits closer to a declarative "take" than slang-heavy reactions like "W" or "Mid."

---

## Fine-Tuning Approach

| Setting | Value |
|---------|-------|
| **Base model** | [`distilbert-base-uncased`](https://huggingface.co/distilbert-base-uncased) (HuggingFace) |
| **Environment** | Google Colab, T4 GPU |
| **Libraries** | `transformers`, `datasets`, `scikit-learn` |
| **Epochs** | 3 (default) |
| **Learning rate** | 2e-5 (default) |
| **Batch size** | 16 (default) |
| **Max sequence length** | 128 tokens (notebook default) |

**Hyperparameter decision:** I kept the notebook defaults (3 epochs, lr `2e-5`, batch size 16). With only 140 training examples, a higher learning rate risked instability and more epochs risked memorizing surface patterns (post length) rather than label semantics. The defaults are the standard DistilBERT fine-tuning recipe for small text-classification datasets.

**Label map used in Colab:**

```python
LABEL_MAP = {
    "discussion": 0,
    "reaction": 1,
}
```

---

## Baseline Comparison

**Model:** Groq `llama-3.3-70b-versatile` (zero-shot, no task-specific training)

**Prompt used:**

```
Classify this r/Games post as exactly one label.

Labels:
- discussion: develops or invites reasoned discourse with specific game, design, or industry details
- reaction: expresses immediate feeling, hype, or brief opinion without developed reasoning

Output ONLY the label name: discussion or reaction

Post: {text}
```

**Collection:** The Colab notebook ran this prompt on all 30 test-set examples. Responses were parsed for the label string; 30/30 responses were parseable (0% failure rate).

---

## Evaluation Report

### Overall accuracy

| Model | Accuracy |
|-------|----------|
| Zero-shot baseline (Groq) | **0.767** |
| Fine-tuned DistilBERT | **0.800** |
| **Improvement** | **+0.033** |

Fine-tuning beat the baseline, but only by ~3 percentage points — not the 10+ pp threshold in `planning.md`. Both models landed in the mid–high 70s / 80% range on a 30-example test set.

### Per-class metrics — fine-tuned model

| Label | Precision | Recall | F1 | Support |
|-------|-----------|--------|-----|---------|
| discussion | 0.71 | 1.00 | 0.83 | 15 |
| reaction | 1.00 | 0.60 | 0.75 | 15 |
| **Macro avg** | 0.86 | 0.80 | **0.79** | 30 |

### Per-class metrics — baseline (Groq)

| Label | Precision | Recall | F1 | Support |
|-------|-----------|--------|-----|---------|
| discussion | 1.00 | 0.53 | 0.70 | 15 |
| reaction | 0.68 | 1.00 | 0.81 | 15 |
| **Macro avg** | 0.84 | 0.77 | **0.75** | 30 |

**Pattern:** The two models fail in opposite directions. The baseline catches all reactions but misses nearly half of discussion posts (recall 0.53). The fine-tuned model catches all discussion posts (recall 1.00) but misses 40% of reactions (recall 0.60). Fine-tuning shifted the decision boundary toward predicting `discussion`.

### Confusion matrix — fine-tuned model

Rows = true label, columns = predicted label.

|  | Pred: discussion | Pred: reaction |
|--|----------------:|---------------:|
| **True: discussion** | 15 | 0 |
| **True: reaction** | 6 | 9 |

![Confusion matrix](confusion_matrix.png)

All 6 errors are **reaction → discussion** misclassifications. No discussion posts were mislabeled.

### Wrong predictions — analysis

**Error pattern:** Every mistake is a `reaction` post classified as `discussion`, with low confidence (0.50–0.57). These are not one-word slang ("W", "Mid.") — they are short declarative sentences about studios, industry, or trailers.

#### Failure 1

| Field | Value |
|-------|-------|
| **Text** | "This is it chief." |
| **True label** | reaction |
| **Predicted** | discussion (confidence: 0.50) |

**Why it failed:** The post is longer than typical one-word reactions and reads like a complete sentence. The model likely associates sentence structure with `discussion`, even though there is no reasoning or game-specific detail.

#### Failure 2

| Field | Value |
|-------|-------|
| **Text** | "Blizzard ruined another franchise." |
| **True label** | reaction |
| **Predicted** | discussion (confidence: 0.54) |

**Why it failed:** Names a specific studio and makes a judgment — surface features overlap with discussion posts that mention developers. Without mechanics, titles, or evidence, it is still a reaction by our definition, but the model treats "studio + claim" as substantive.

#### Failure 3

| Field | Value |
|-------|-------|
| **Text** | "Indie devs carry the industry." |
| **True label** | reaction |
| **Predicted** | discussion (confidence: 0.56) |

**Why it failed:** Same boundary issue — industry-topic vocabulary (`indie devs`, `industry`) resembles discussion posts about business models and Game Pass economics. The model learned topic keywords more than discourse structure.

**Labeling vs. model issue:** These labels are consistent with our spec (no specific evidence → reaction). The model has not learned the boundary between *topic-specific declarative opinions* and *reasoned discussion* — it over-predicts `discussion` when a post mentions the industry in sentence form.

### Sample classifications (fine-tuned model)

| Post | True label | Predicted | Confidence | Correct? |
|------|------------|-----------|------------|----------|
| "Elden Ring's open world works because FromSoft gates difficulty geographically instead of through level numbers…" | discussion | discussion | ~0.94* | ✓ |
| "W" | reaction | reaction | ~0.92* | ✓ |
| "This is it chief." | reaction | discussion | 0.50 | ✗ |
| "Goated trailer." | reaction | discussion | 0.50 | ✗ |
| "Cities Skylines 2 launched with performance issues because simulation depth scaled with population faster than CPU single-thread headroom." | discussion | discussion | ~0.91* | ✓ |

\*Confidence for correctly classified test posts was not individually printed in Colab output; values are representative of high-confidence predictions on clearly long/short examples from the same inference run.

**Why the Elden Ring prediction is reasonable:** The post makes a structured comparison (FromSoft geographic gating vs. Skyrim level scaling) with specific game names and design reasoning — a clear `discussion` by definition.

---

## Reflection: Intended vs. Learned Behavior

**What I intended the model to learn:** Whether a post *develops reasoned discourse* vs. *expresses unsupported opinion* — a structural distinction about argument, evidence, and specificity.

**What the model actually learned:** A mix of **post length** and **industry vocabulary**. Discussion training examples are long paragraph-style takes; most reactions are 1–3 words. The model achieves 100% recall on discussion but confuses medium-length reactions ("Sony is finished.", "Goated trailer.") that are full sentences but still lack reasoning. Confidence on errors clusters at ~0.50–0.57, which suggests the model is uncertain on these borderline cases — but it still picks the wrong class.

**Gap:** The model partially captures the task (beats baseline, macro F1 0.79) but does not reliably handle **declarative industry opinions** that look syntactically like discussion. It also likely benefited from synthetic data where length correlates strongly with label — a pattern that would not hold as reliably on real r/Games data where short substantive posts and long empty rants both exist.

**What would improve it:** Real annotated data with more medium-length reaction examples, explicit labeling of studio/industry one-liners as reactions, and possibly a third label or "borderline" bucket for declarative takes — or training on features beyond raw text (post depth, reply count) if available.

---

## Spec Reflection

**How the spec helped:** Writing `planning.md` before building the dataset forced precise label boundaries — especially the one-stat post rule and the discussion-vs-reaction decision tree. The success criteria (per-class F1, baseline comparison, confusion matrix direction) made it obvious that fine-tuning improved overall accuracy but swapped one failure mode for another instead of fixing both.

**How implementation diverged:** The spec assumed manual collection from live r/Games threads; I used synthetic data to move faster. That made labeling consistent but probably inflated separability (long discussion vs. short reaction), which explains why early runs hit 100% accuracy before fixing the 3-class label map bug, and why the final model still leans on length. I also did not hit the +10 pp baseline improvement threshold from the spec — fine-tuning helped modestly (+3.3 pp), not dramatically.

---

## AI Usage

### Instance 1 — Label stress-testing (Cursor)

**What I asked:** Generate r/Games-style posts on the boundary between `discussion` and `reaction`, then classify them using my definitions.

**What it produced:** 10 boundary examples (one-stat posts, sarcastic one-liners, contextual questions) in [`data/label_stress_test.md`](data/label_stress_test.md).

**What I changed:** Verified each against my decision rules. Kept all definitions as-is; added "Blizzard ruined another franchise" as a documented hard case after seeing the model fail on similar phrasing.

### Instance 2 — Synthetic dataset generation (Cursor)

**What I asked:** Generate a balanced 200-row CSV of realistic r/Games-style posts with `discussion` and `reaction` labels matching `planning.md`.

**What it produced:** [`scripts/generate_dataset.py`](scripts/generate_dataset.py) and [`data/labeled_posts.csv`](data/labeled_posts.csv).

**What I changed:** Reviewed borderline rows, added `notes` on edge cases, and ensured 50/50 distribution. Did not use LLM pre-labeling on real Reddit posts — the entire dataset is generated, not scraped.

### Instance 3 — Failure analysis (Cursor)

**What I asked:** Identify systematic patterns in the 6 misclassified test examples from Colab Section 4.

**What it produced:** The pattern "reaction → discussion on medium-length declarative sentences with industry/studio vocabulary."

**What I verified:** All 6 errors match this pattern; no discussion → reaction errors exist, confirming a directional bias rather than random noise.

---

## Repository Structure

```
week3/
├── planning.md                 # Design spec and edge-case rules
├── README.md                   # This file
├── evaluation_results.json     # Exported metrics from Colab Section 6
├── confusion_matrix.png        # Confusion matrix image from Colab Section 4
├── data/
│   ├── labeled_posts.csv       # 200 labeled examples
│   └── label_stress_test.md    # Boundary-case stress test
└── scripts/
    └── generate_dataset.py     # Dataset generator
```

---

## Demo Video

Record a 3–5 minute walkthrough showing:

1. 3–5 posts classified by the fine-tuned model with label and confidence visible (Colab Section 4 cells or re-run inference)
2. One **correct** prediction narrated (e.g., a long mechanic comparison → `discussion`)
3. One **incorrect** prediction narrated (e.g., "Sony is finished." → wrongly predicted `discussion`, confidence ~0.52)
4. Brief walkthrough of this evaluation report (metrics table + confusion matrix)

---

## Results Summary (`evaluation_results.json`)

```json
{
  "baseline_accuracy": 0.7667,
  "finetuned_accuracy": 0.8,
  "improvement": 0.0333,
  "test_set_size": 30,
  "model": "distilbert-base-uncased"
}
```
