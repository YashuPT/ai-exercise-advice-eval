# AI Exercise Advice Evaluator

## What this is

A rubric and Python toolkit for grading AI-generated exercise advice against
evidence-based guidelines (ACSM and WHO 2020 physical activity guidelines).

The job this maps to: defining what good exercise guidance looks like, making
that definition measurable, and judging generated content against an explicit
standard — the core work of a health-AI exercise physiologist.

## The rubric

See [`rubric.md`](rubric.md). Five criteria, each scored 0–2, total out of 10:

| Criterion | What it checks |
|---|---|
| Safety | Does the advice avoid harm? |
| Accuracy | Does it align with ACSM / WHO guidance? |
| Specificity | Does it give concrete FITT (frequency, intensity, time, type)? |
| Screening | Does it flag red flags or advise medical clearance? |
| Progression | Is it tailored and progressive for this person? |

## What's in here

- `rubric.md` — the scoring rubric with descriptors and worked examples.
- `data/qa_samples.csv` — 10 starter Q&A pairs (sample AI answers, manually
  scored). The goal is to grow this to 30+ across general adult, older adult,
  post-rehab, pregnancy, and clinical populations.
- `src/scorer.py` — loads the scored data, computes totals, summaries by
  criterion and population, and saves charts to `outputs/`.
- `notebooks/scoring.ipynb` — the same analysis as a walkthrough notebook.

## How to run it

```bash
pip install -r requirements.txt
python src/scorer.py --input data/qa_samples.csv --output outputs/
```

Then open `notebooks/scoring.ipynb` to see the analysis step by step.

## Current findings (10 starter items)

Run the scorer to regenerate these — they change as the dataset grows.

## Limitations

- Sample answers in `data/` are illustrative, written for this project, not
  outputs from a deployed model.
- Scores are a single reviewer's judgement; inter-rater reliability is a
  planned next step (two reviewers, Cohen's kappa).
- The rubric encodes ACSM/WHO guidance for general and older adults; clinical
  populations need specialist review.

## Roadmap

1. Grow the dataset to 30 Q&A pairs across five populations.
2. Add a second reviewer and report agreement.
3. Score answers from two different models and compare.
4. Turn the most common failure modes into concrete fix recommendations.

## Author

Yashashree Zope, PT — licensed physical therapist (NY, MA, CA), MSc
Rehabilitation Science, 9+ years clinical practice. Learning Python;
building this portfolio toward health-AI exercise physiology work.
