# Elay Guez Thesis Talk — sources and references

Kept here so none of it gets lost.

## Design reference

The bento layout system this deck is built on comes from:

**https://dribbble.com/shots/23784886-Bento-Style-Presentation**

Measured from that shot and used throughout: page `#FFFFFF`, cell `#F4F6F8`, corner radius 28
at 1920 px wide, outer margin 64, gap between cells 26, dark circular badge `#1C1E1F`.

## Papers cited on slides

| Slide | Citation |
|---|---|
| 2 | Stephens & Krebs (1986), *Foraging Theory*, Princeton University Press |
| 5 | Hills, Todd & Goldstone (2008), Figure 1b, *Search in external and internal spaces* |
| 9 | Hills, Todd & Goldstone (2008, 2010) — 41 and 67 participants |
| 11 | Hart et al. (2017), *Creative foraging: an experimental paradigm for studying exploration and discovery*, PLOS ONE |
| 12 | Hart et al. (2018), *Creative exploration as a scale-invariant search on a meaning landscape*, Nature Communications |
| 18 | Kedrick et al. (2026), *Creative foraging and the explore–exploit trade-off in knowledge networks*, Cognition |

## Pre-registrations the slides are built from

- **Study 1 (Creative Foraging Game)** — AsPredicted, `10_spatial_and_cfg_aspredicted_pre_registration_v2.docx`.
  Three confirmatory measures: switching rate, tendency to explore vs exploit, number of clusters.
  Number of galleries (shapes kept) is explicitly exploratory, with no predicted direction.
- **Study 2 (Wikipedia Task)** — AsPredicted #284638, https://aspredicted.org/85tn5g.pdf.
  One confirmatory measure: the composite switching score (PC1 of three switch counts).
  One-sided Welch t-test; Wikipedia page-duration, topic and writing signals are its components.
- **Study 3 (Battery)** — `Battery_Experiment_Pre_Registration_V6.docx`.
  Confirmatory pair: Creative Foraging Game × Verbal Fluency Task, on three measures,
  one-sided, Benjamini-Hochberg at q = .05. Wikipedia comparisons exploratory.
  100 undergraduates at Indiana University; 80% power for r = .25, r = .29 after correction.

## Data the figures are computed from, not retyped

- **Study 1 results** — `thesis-spatial-cfg/outputs/cfg-Spatial_Game_1-2026-05-25T21-07-00/…_measures.csv`,
  212 participants, 104 clumpy and 108 diffuse.
- **Study 2 results and the overlap curves** — `wikipedia-task-analysis-engine/output/m72_new_per_participant.csv`
  and `m72_old_vs_new_comparison.csv`, 138 participants, 73 clumpy and 65 diffuse.
- **Manipulation check** — `wikipedia-task-analysis-engine/output/m77_manipulation_check.csv`,
  72 clumpy and 60 diffuse in the spatial task.
- **The EDA wall** — 40 charts taken from `wikipedia-task-analysis-engine/output/`, out of
  80 numbered analyses and 135 charts and reports in total.

## Conventions used in the two results charts

Every effect size is **clumpy minus diffuse**, so the axis can be labelled by group rather than by
hypothesis: left is higher in diffuse, right is higher in clumpy. The shaded band is the range of
effects the sample could not have detected: d = 0.38 for Study 1 and d = 0.48 for Study 2, at 80%
power. Whiskers are 95% confidence intervals.
