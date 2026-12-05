# Report rewrite: review against the approved plan

Reviewed on 2026-12-06. Scope: the complete English report, including its abstract, main text, captions, and appendices.

The review covered the research narrative, algorithm explanation, interpretation of results, evidence, writing, and page layout. The current report has 24 pages, including the complete algorithm section, expanded discussion, and dedicated Limitations section. Its PDF hash and numerical checks are recorded in [verification.json](evidence/verification.json).

| Approved plan | Gap addressed in the rewrite | Final location and check |
|---|---|---|
| Center the report on the eight-value sweep and three findings. | Different findings needed different comparisons, with a consistent study scope from abstract to conclusion. | Abstract, Sections 1 and 5–7. The full sweep supports non-monotonicity; task curves support different best values; individual seeds support reliability. |
| Rewrite the report as a connected account of the project. | Method descriptions, experimental settings, and results needed distinct roles and a clear reading order. | Introduction → tasks and MDP → model and PPO → experimental setup → results and discussion → limitations → conclusion. Detailed tables, implementation settings, and complete configuration plots are in Appendices A–C. |
| Explain the complete RL procedure accurately. | The intuitive meaning of advantage, fixed rollout policy, repeated optimization, and actor–critic connection needed explicit explanation. | Sections 2–4 and Algorithm 1 connect observations, sampled commands, rewards, value estimates, GAE, normalized actor advantages, critic targets, and minibatch updates. Deterministic transitions, seed effects, both reward formulas, and frozen evaluation are specified. |
| Give each finding evidence and an interpretation. | Seed discussion needed a clipping-specific feedback mechanism; task comparisons needed clear separate-policy wording; extremes and budget effects needed concrete supporting measurements. | Section 5.1: success, returns, approximate KL, and clip fraction. Section 5.2: separately trained policies at clips 0.05/0.5, checkpoint ranking reversal, and task coordination. Section 5.3: counts, trajectories, and the update–sampling feedback loop. Sections 5.4–5.6: budget-dependent ranking, reward/completion and interaction cost, and initial-state generalization. Section 6: study limitations. |
| Preserve and organize all results and figures. | Figures needed to support the surrounding argument, with complete results available together. | All eight six-panel figures remain in Appendix C, ordered Z/G/F/A/B/C/E/D. Appendix A retains all numerical tables. The original figures, scales, experimental records, and group letters are preserved. |
| Remove repetition and defensive exposition. | Reverse contrasts, repeated settings, repeated conclusions in captions, and ambiguous transfer wording weakened the account. | The report states the implemented procedure directly. Tables summarize hyperparameters; the algorithm equations state their operative values; captions identify the plotted evidence. The abstract presents observations and gives discussion one closing sentence. |
| Recheck the rewritten content and actual PDF. | Section presence alone did not establish explanation quality or readable pagination. | Full prose review; code/protocol cross-check; all-page visual review; full-size inspection of key pages; warning-free build; numerical, citation, and figure verification. The complete algorithm, supporting figures, matched episode comparison, and conclusion were inspected in the rendered PDF. |

## Findings and evidence

| Finding | Direct observations | Interpretation in the report |
|---|---|---|
| Performance is non-monotonic in clipping range. | Both complete success profiles; opening at 0.01/0.05/1.0; small- and large-clip learning curves and diagnostics. | Narrow clipping accompanies slow improvement; wide clipping permits large action-distribution changes with weak opening performance. |
| The best observed clip differs between task settings. | Closing peaks at 0.5 and opening at 0.05; the two values have different checkpoint trajectories and final success. | Pushing and coordinated opening place different demands on updates. The opening ranking reversal also makes the training budget relevant. |
| Clipping affects reliability across training seeds. | All 80 outcomes; opening counts 48/50/49/47/0 at 0.025 versus 50/50/50/49/50 at 0.05; four-checkpoint seed curves. | Clipping shapes how early experience changes the policy, which changes subsequent rollouts and can amplify differences between seeds. |

## Verification

- The artifact verifier checked 406 imported files, 80 trained policies, 320 checkpoint evaluations, 16,000 evaluation trials, 16 group summaries, and 4,624 aggregate curve points.
- All 48 configuration panels retain their established axis policy. The full numerical tables are separate from the result figures.
- Citation and cross-reference checks pass. The final build has no undefined references or layout warnings.
- The review included every rendered page and full-size checks of the method, evaluation, results, conclusion, and appendix plots.
- The experiment data, figures, tables, plotting scripts, and presentation files match the pre-rewrite commit. Existing bibliography entries are preserved, with two official sources added for LIBERO and MuJoCo.

All seven items above are addressed in this report revision. The detailed review record is [report_rewrite_review.json](evidence/report_rewrite_review.json).

## Expanded discussion and rationale

The follow-up revision adds the reasons for selecting LIBERO, PPO, and the two tasks. LIBERO's official task count is 130. Closing and opening each have a complete progress definition, reward equation, and success condition.

The discussion now has six subsections: non-monotonic performance, task-dependent preferred clips, seed reliability, training-budget effects, reward/completion and interaction cost, and initial-state generalization. Interpretation is tied to the corresponding recorded outcomes. Section 6 collects algorithmic limitations and limitations concerning task/reward scope, optimization settings, sampling resolution, and physical transfer. New measurements and source checks are recorded in [discussion_expansion_review.json](evidence/discussion_expansion_review.json).

## Complete algorithm expansion

Section 3 now contains nine subsections covering the visual representation, Gaussian policy, rollout collection, value targets and GAE, clipped actor objective, joint actor–critic loss, minibatch optimization, policy diagnostics, and complete pseudocode. Equations specify the actual implementation, including sampled versus executed commands, per-minibatch sample-SD normalization, success/timeout/rollout boundaries, entropy coefficient zero, shared projection gradients, and all optimizer settings. Diagnostic definitions appear once in Section 3.8.

The Gaussian formulas, 240 clipping cases and their gradients, GAE boundary handling, and gradient-clipped Adam updates passed numerical checks against SB3 2.4.1 and PyTorch. The final PDF preserves the original results and figures; the method spans pages 4–10 with all equations and complete pseudocode. See [algorithm_expansion_review.json](evidence/algorithm_expansion_review.json).

## Algorithm understanding: design reasons and tradeoffs

The report now explains why PPO alternates limited batch reuse with fresh interaction; why a value baseline preserves the expected policy gradient and can reduce variance; how GAE at lambda 0 and 1 connects short bootstrapped estimates to longer sampled returns; and how clipping range, learning rate, and epoch count jointly influence policy change. Section 3.5 explains why all positive clip values give the same first actor gradient when inputs, parameters, and the minibatch are fixed. Section 6 connects interaction, exploration, and estimation limits to the observed opening failures and seed variation.

All eight clip values passed the equal-initial-gradient check. The GAE endpoint formulas passed 18 cases spanning successful termination, timeout, and rollout boundaries. The baseline identity was checked algebraically. See [algorithm_understanding_review.json](evidence/algorithm_understanding_review.json).
