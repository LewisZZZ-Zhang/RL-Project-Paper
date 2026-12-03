# Final-project requirements review

Reviewed on 2026-12-03 against the existing [formal instructions](data/course_requirements/RL_Fall_2026_Final_Project_Instructions.md) and [classroom notes](data/course_requirements/FinalProject-20260103.md). The original PDFs were unavailable, so this review covers the repository texts and cannot rule out additional LMS or classroom instructions. Neither text specifies a page limit or mandatory paper template.

The submitted experimental content meets these texts. Actual team membership, participation in a ten-minute presentation, and course submission remain unverified. No additional experiment is needed to meet the documented experimental requirements.

## Reviewed versions

- Current paper: the Z/G narrative revision in this checkout; its compiled hash is recorded in `evidence/verification.json`. Historical reviews remain preserved separately.
- Clean source submission: [submission-eight-clips](https://github.com/LewisZZZ-Zhang/rl_project/tree/submission-eight-clips), commit `9430d3bef9288373ed9a5df9b0a8614d4269cb53`.
- Historical experiment evidence: `e84d1a44279f38d11151849c128e2501aa28daee`, unchanged.

Use the clean submission branch for the code deliverable. Its [configuration index](https://github.com/LewisZZZ-Zhang/rl_project/blob/submission-eight-clips/configs/README.md) and environment instructions are the current entry points. The paper's historical reproduction example explicitly refers to the original experiment repository and its old paths; it does not describe the reorganized submission tree.

## Requirement-by-requirement check

| Requirement | Evidence and assessment |
|---|---|
| Introduction and motivation | Met: Introduction explains the clipping-range question and why PPO and LIBERO are suitable. |
| Environment and MDP formulation | Met: tasks, observations, actions, transitions, initial-state distribution, reward, discount and termination are described. Full simulator state is distinguished from the agent's partial observation. |
| At least one algorithm, explanation and pseudocode | Met: PPO-Clip objective, critic, GAE, bootstrap handling and Algorithm 1. Existing SB3 code is explicitly attributed; classroom notes permit existing repositories and generative AI with process disclosure. |
| Fixed environment/algorithm with parameter lists | Met: fixed-settings table, equations and implementation appendix. Within each task, only clip varies; task-specific rewards and budgets are disclosed. |
| Two hyperparameter configurations | Met: Z=0.01 and G=0.025 are the primary comparison; all eight configurations are retained. The notes use A/B as generic configuration labels, not mandatory historical experiment IDs. No labels or values have been reassigned. The focus was selected after seeing results. |
| Good and bad behavior, interpreted using reward and diagnostics | Met with explicit scope: opening Z has 3.2% mean success versus G at 77.6%; G still has one 0/50 seed. Both have five-seed reward, approximate-KL and clip-fraction curves in the main Results section. Closing also remains reported. Selected matched videos illustrate behavior, not aggregate success. |
| At least five independent training runs, mean and standard deviation | Met: five seeds per task/configuration, 16 conditions and 80 runs. All seeds are retained. Tables and bands use sample SD across training seeds, not trial-level SD or standard error. |
| Training and test reward in one plot per condition | Met: 16 reward panels combine stochastic training, all-50-state evaluation and the held-out 20-state test subset. Axes are environment steps and episode return. Only four evaluation checkpoints were measured; no extra measurements are implied. |
| Two sanity-check plots per condition | Met: approximate KL and clip fraction against environment steps, with mean and sample SD. Interpretations and limitations of both diagnostics are stated. |
| Six panels for the base two-configuration comparison | Met: opening Z/G provides two configurations times three metrics. Including closing yields 12 Z/G panels; all eight configurations yield 48 panels. Each configuration has its own six-panel figure. |
| Performance, failures, interpretation and limitations | Met: full seed outcomes, reward-versus-success failure example, extreme clips, uncertainty, sequential extensions and scope limitations are discussed. No significance or universal-optimum claim is made. |
| Conclusion | Met: summarizes task-dependent clipping results and limits. |
| Structured, commented source; every class/function documented | Met for documentation coverage in the clean submission: all 72 owned Python classes/functions in src/, scripts/ and tests/ have docstrings. All 19 paper-script definitions also have docstrings. Representative core documentation was inspected; coverage is not a claim of exhaustive documentation quality or correctness. Third-party code is excluded from these counts. |
| Presentation slides | Prepared: [native Google Slides](https://docs.google.com/presentation/d/1AA4HBBNhVrjlJvdgrLC9WvEbMQCF86KgbQI4C4cH7E0/edit) has 25 pages (14 main, 11 backup), English notes on every page and a 600-second main speaking plan. Includes the matched Z/G video. Repository slides are obsolete. |
| Ten-minute video or in-person presentation; all members participate | Unverified: slides and an outline do not establish that a presentation occurred. |
| Group of 3–4 students; one submission per group | Unverified: the current author field lists Lewis Zhang only. Actual membership, contribution and submission details must reflect the real team. |
| Deliver paper, slides, source and presentation to the course | Unverified: availability on GitHub does not establish delivery to the instructor/LMS. |

## Verification rerun

The submission verifier passed in the earlier structural review; the paper verifier was rerun for this narrative revision. No new source-code or training changes were made. The paper audit checked 406 imported file hashes, 80 runs, 320 checkpoint evaluations, 16,000 evaluation episodes, 16 numerical summaries and 4,624 aggregate curve points. The paper and clean submission retain byte-identical final result tables and campaign audit. This narrative revision adds a seed matrix and connecting mean profiles; its derived figure PDFs therefore need not be byte-identical to the earlier submission figures. The main PDF has 20 portrait pages; the native Google Slides has 25 pages. PDF readability and references passed automated checks, and a representative six-panel configuration figure was visually inspected.

All 80 canonical configuration files passed provenance/hash and protocol validation. The 13 unit tests had passed in the original normal Conda environment after configuration reorganization; this review reran the artifact verifiers, not those environment-dependent unit tests. No training or evaluation was rerun. The current verification script excludes the obsolete repository slides; native Slides notes, structure, exports and embedded video are checked separately. Raw checkpoints/videos remain external; this review validates the saved audit records rather than rereading all external artifacts. Fresh Conda installation of the packaged recipe remains untested and is disclosed in the environment instructions; that is a reproducibility-check limitation, not a new course requirement.

See [machine-readable review](evidence/submission_requirements_review_2026-12-03.json) and [paper verification](evidence/verification.json).

## Corrections to the previous checklist

The previous checklist evaluated the larger research branch and reported 32 undocumented helper definitions out of 131. That finding does not describe the current clean submission: all 72 retained definitions have docstrings. Page counts are version-specific: the earlier organization had 19 pages; the current Z/G-focused report has 20 portrait pages. This review supersedes those checklist statements without changing the historical experiment records.

## Narrative revision: primary Z/G comparison

Three conclusions now have distinct supporting evidence: all-eight mean profiles for non-monotonicity; the F/E cross-task winner table for different best observed values; and the 80-policy seed matrix for reliability. The uniform-extreme-failure observation is restricted to opening, with closing counterexamples stated explicitly. The original instructor requirements and imported experiment records are unchanged. See `evidence/conclusions_and_primary_comparison.json` for the numerical evidence map.
