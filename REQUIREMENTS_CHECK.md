# Final-project requirements review

Reviewed on 2026-12-03 against the existing [formal instructions](data/course_requirements/RL_Fall_2026_Final_Project_Instructions.md) and [classroom notes](data/course_requirements/FinalProject-20260103.md). The original PDFs were unavailable, so this review covers the repository texts and cannot rule out additional LMS or classroom instructions. Neither text specifies a page limit or mandatory paper template.

The submitted experimental content meets these texts. Actual team membership, participation in a ten-minute presentation, and course submission remain unverified. No additional experiment is needed to meet the documented experimental requirements.

## Reviewed versions

- Paper and compiled PDFs: `017c2d179226f94a41d8dbd08d6b9e75ab82fa68`.
- Clean source submission: [submission-eight-clips](https://github.com/LewisZZZ-Zhang/rl_project/tree/submission-eight-clips), commit `9c1088a2fafd194731233034fad146bceb839cdf`.
- Historical experiment evidence: `e84d1a44279f38d11151849c128e2501aa28daee`, unchanged.

Use the clean submission branch for the code deliverable. Its [configuration index](https://github.com/LewisZZZ-Zhang/rl_project/blob/submission-eight-clips/configs/README.md) and environment instructions are the current entry points. The paper's historical reproduction example explicitly refers to the original experiment repository and its old paths; it does not describe the reorganized submission tree.

## Requirement-by-requirement check

| Requirement | Evidence and assessment |
|---|---|
| Introduction and motivation | Met: Introduction explains the clipping-range question and why PPO and LIBERO are suitable. |
| Environment and MDP formulation | Met: tasks, observations, actions, transitions, initial-state distribution, reward, discount and termination are described. Full simulator state is distinguished from the agent's partial observation. |
| At least one algorithm, explanation and pseudocode | Met: PPO-Clip objective, critic, GAE, bootstrap handling and Algorithm 1. Existing SB3 code is explicitly attributed; classroom notes permit existing repositories and generative AI with process disclosure. |
| Fixed environment/algorithm with parameter lists | Met: fixed-settings table, equations and implementation appendix. Within each task, only clip varies; task-specific rewards and budgets are disclosed. |
| Two hyperparameter configurations | Met: A=0.1 and B=0.2 are retained; C, Z, D, E, F and G extend the comparison. No labels or values have been reassigned. |
| Good and bad behavior, interpreted using reward and diagnostics | Covered with a qualification: opening A has a higher observed mean and lower dispersion than B; B has a 0/50 seed. Closing A/B are both strong. Z/D provide explicit near-failure opening conditions. The notes specify no numerical threshold for “bad”; do not describe B as failing on both tasks. |
| At least five independent training runs, mean and standard deviation | Met: five seeds per task/configuration, 16 conditions and 80 runs. All seeds are retained. Tables and bands use sample SD across training seeds, not trial-level SD or standard error. |
| Training and test reward in one plot per condition | Met: 16 reward panels combine stochastic training, all-50-state evaluation and the held-out 20-state test subset. Axes are environment steps and episode return. Only four evaluation checkpoints were measured; no extra measurements are implied. |
| Two sanity-check plots per condition | Met: approximate KL and clip fraction against environment steps, with mean and sample SD. Interpretations and limitations of both diagnostics are stated. |
| Six A/B panels for the base comparison | Met per task: two configurations times three metrics. Two tasks yield 12 A/B panels; all eight configurations yield 48 panels. Each configuration now has one six-panel figure with the same layout. |
| Performance, failures, interpretation and limitations | Met: full seed outcomes, reward-versus-success failure example, extreme clips, uncertainty, sequential extensions and scope limitations are discussed. No significance or universal-optimum claim is made. |
| Conclusion | Met: summarizes task-dependent clipping results and limits. |
| Structured, commented source; every class/function documented | Met for documentation coverage in the clean submission: all 72 owned Python classes/functions in src/, scripts/ and tests/ have docstrings. All 18 paper-script definitions also have docstrings. Representative core documentation was inspected; coverage is not a claim of exhaustive documentation quality or correctness. Third-party code is excluded from these counts. |
| Presentation slides | Prepared: slides/slides.pdf has 12 pages; the speaking outline allocates 600 seconds. |
| Ten-minute video or in-person presentation; all members participate | Unverified: slides and an outline do not establish that a presentation occurred. |
| Group of 3–4 students; one submission per group | Unverified: the current author field lists Lewis Zhang only. Actual membership, contribution and submission details must reflect the real team. |
| Deliver paper, slides, source and presentation to the course | Unverified: availability on GitHub does not establish delivery to the instructor/LMS. |

## Verification rerun

The submission verifier and paper verifier both passed during this review. The paper audit checked 406 imported file hashes, 80 runs, 320 checkpoint evaluations, 16,000 evaluation episodes, 16 numerical summaries and 4,624 aggregate curve points. The paper and clean submission contain byte-identical final result tables, campaign audit and all nine result PDFs. The main PDF has 19 portrait pages; slides have 12 pages. PDF readability and references passed automated checks, and a representative six-panel configuration figure was visually inspected.

All 80 canonical configuration files passed provenance/hash and protocol validation. The 13 unit tests had passed in the original normal Conda environment after configuration reorganization; this review reran the artifact verifiers, not those environment-dependent unit tests. No training or evaluation was rerun. Raw checkpoints/videos remain external; this review validates the saved audit records rather than rereading all external artifacts. Fresh Conda installation of the packaged recipe remains untested and is disclosed in the environment instructions; that is a reproducibility-check limitation, not a new course requirement.

See [machine-readable review](evidence/submission_requirements_review_2026-12-03.json) and [paper verification](evidence/verification.json).

## Corrections to the previous checklist

The previous checklist evaluated the larger research branch and reported 32 undocumented helper definitions out of 131. That finding does not describe the current clean submission: all 72 retained definitions have docstrings. The previous 20-page count is also obsolete; the current paper has 19 portrait pages. This review supersedes those checklist statements without changing the historical experiment records.
