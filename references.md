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
| 13 | Hart et al. (2017), Figure 4, *Creative foraging*, PLOS ONE. Taken from the paper's own PDF, `10.1371/journal.pone.0182133.g004`. The inset bar chart (minimal-to-actual path length ratio) and the figure's one-line caption were painted out. The slide carries no subtitle: the figure has its own legend and Elay narrates it. PLOS ONE is CC BY. |
| 19 | Kedrick et al. (2026), *Creative foraging and the explore–exploit trade-off in knowledge networks*, Cognition |

### Added after the December 2026 talk

Slide numbers in this block follow the 48-slide deck.

| Slide | Citation |
|---|---|
| 4, 46 | Hills, Todd, Lazer, Redish & Couzin (2015), *Exploration versus exploitation in space, mind, and society*, Trends in Cognitive Sciences, 19(1), 46-54. Source of "seeking a goal under uncertainty". |
| 11 | Hills, Todd & Goldstone (2008), p. 806: giving-up time in the posttest, 21.2 s clumpy, 13.8 s diffuse, t(39) = 2.24, d = 0.70. The change in time on a set (+17.1 s, -16.3 s, d = 0.83, p. 805) is in the source line only. |
| 18, 28, 42 | Hills, Todd & Goldstone (2010), Experiment 1: posttest only, 85.6 s clumpy, 70.0 s diffuse, F(1,65) = 6.05, p = .02. The paper also has a pretest. |
| 42, 46 | Malaie, Karimi, Jahanitabesh, Bargh & Spivey (2023), Cognitive Science, 47(8), e13327. Read in part. |
| 42, 46 | Malaie, Spivey & Marghetis (2024), *Divergent and convergent creativity are different kinds of foraging*, Psychological Science, 35(7), 749-759, N = 143. |
| 45 | The cluster rule is the published code of Hart et al. (2017), run on one Study 1 player. |

Demographics (slide 41) come from the Prolific exports: 186 of 212 and 133 of 138 profiles were available.
The creative game ran 12 minutes (median 719 s over the 212 players).
Study 2's spatial rounds ran 1 minute each, five of them: 60.0 s per round in the study's own logs.

Slide 10: the design is described on p. 803 (2008) and pp. 594-595 (2010). The maps and
paths are Figure 1, p. 804 (2008). Only SULMPA, SLAP and PLUM are the papers' own examples.
Slides 9, 18, 28 and 38: the maps are the task's production maps, the paths are the two rounds Elay
played in the Spatial Search Recorder, the same two rounds on all four slides, not a participant's. Both rounds ran on
production map 1, so every still map in the deck is map 1 too.
Slide 4: the pin, brain and bulb icons follow the Lucide set (ISC licence).
Slide 8: the 2010 paper also has an Experiment 2 (41 people, resources visible from the start), with
no reliable effect, F(1, 38) = 2.10, p = .15. So 41 and 67 are not all the experiments there are.
The green tick covers the anagram task only. No study cited here ran animal listing after a spatial task.
Slides 18 and 28: the reason for measuring only the after is Elay's, given on 23 December 2026.

## Pre-registrations the slides are built from

- **Study 1 (Creative Foraging Game)** — AsPredicted, `10_spatial_and_cfg_aspredicted_pre_registration_v2.docx`.
  Three confirmatory measures: switching rate, tendency to explore vs exploit, number of clusters.
  Number of galleries (shapes kept) is explicitly exploratory, with no predicted direction.
- **Study 2 (Wikipedia Task)** — AsPredicted #284638, https://aspredicted.org/85tn5g.pdf.
  One confirmatory measure: the composite switching score (PC1 of three switch counts).
  One-sided Welch t-test; Wikipedia page-duration, topic and writing signals are its components.
- **Study 3 (Battery)** — AsPredicted #318840, filed 20 Oct 2026, and
  `Battery_Experiment_Pre_Registration_V8.docx`. Three Spearman rank correlations between
  the Creative Foraging Game and the Verbal Fluency Task, one per dependent variable,
  one-sided in the positive direction, Benjamini-Hochberg at q = .05. Wikipedia comparisons
  exploratory. 100 participants, 50 in each order, after exclusion; a university lab sample,
  with Peter Todd at Indiana.
  Order: Creative Foraging Game first and Verbal Fluency Task last, or the reverse; the
  Wikipedia Task is always second, followed by an unrelated filler task; every session ends
  with a questionnaire for that filler task, which is not part of the study.
- **The Hills replication** — `Registered_Report_Hills_Replication___Elay_Guez___V3`,
  spatial foraging into a repeated anagram task, N = 200 on Prolific. This is the replication
  slide 25 refers to.

## Data the figures are computed from, not retyped

- **Study 1 results** — `thesis-spatial-cfg/outputs/cfg-Spatial_Game_1-2026-05-25T21-07-00/…_measures.csv`,
  212 participants, 104 clumpy and 108 diffuse.
- **Study 2 results and the overlap curves** — `wikipedia-task-analysis-engine/output/m72_new_per_participant.csv`
  and `m72_old_vs_new_comparison.csv`, 138 participants, 73 clumpy and 65 diffuse.
- **Manipulation check** — `wikipedia-task-analysis-engine/output/m77_manipulation_check.csv`,
  72 clumpy and 60 diffuse in the spatial task.
- **The EDA wall** — 40 charts taken from `wikipedia-task-analysis-engine/output/`, out of
  80 numbered analyses and 135 charts and reports in total.

## How explore and exploit are separated in the spatial task

There is no formula and no threshold on a single number. `m76_apply_model.py` trains a
gradient-boosted classifier on hand-labelled segments and applies it to movement features:
angular speed, sinuosity (path over displacement), radius of gyration, first-passage time and
resource density, each in a rolling window, smoothed, with a decision threshold of 0.45.
Only what sits on top of those labels is arithmetic:

- **bout length** — the end minus the start of one unbroken run of the same label.
- **share of circling** — total time labelled exploit over the total labelled time
  (`pct_time_exploit`). Circling is what drives that label, through angular speed and
  sinuosity, but the variable is not literally a count of circles.

Slides 14 and 15 say this in those words. Slide 15 names the classifier out loud.

## The Study 2 session timeline

`tools/gen_wiki_timeline.py` builds `assets/gen/wiki_timeline.jpg` from the analysis engine's
`data/cleaned_new/Game.csv`. It reads that file and writes nothing back to it. Each row opens
with a grey **page 0**, the stretch from the start of the trial to the first article opened,
which is the participant reading the question and running the first search; drawing it makes
every row start flush at zero. Colours are one per article, reused when a participant returns
to a page they have already read. The ten participants are chosen to span few to many pages.

## Conventions used in the two results charts

Every effect size is **clumpy minus diffuse**, so the axis can be labelled by group rather than by
hypothesis: left is higher in diffuse, right is higher in clumpy. The shaded band is the range of
effects the sample could not have detected: d = 0.38 for Study 1 and d = 0.48 for Study 2, at 80%
power. Whiskers are 95% confidence intervals.

A red dot marks the predicted side at a fixed ±0.60. It is a direction, not a size. Both charts
reveal in two steps: the predictions alone, then the measured effects and the band.

Study 2's hypothesis, from AsPredicted #284638: participants in the diffuse condition will
**switch more** during the Wikipedia Task than participants in the clumpy condition. So every
switching measure is predicted left of zero. The **reading-only streak** is the mean run of
consecutive pages with no writing, so more switching makes it shorter and the same hypothesis
puts it right of zero. That measure is exploratory: the pre-registration names only page
duration, semantic distance and writing, and the slide says so.
