# Report rewrite: review against the approved plan

Reviewed on 2026-12-06. Scope: the complete English report, including its abstract, main text, captions, and appendices.

The review covered the research narrative, algorithm explanation, interpretation of results, evidence, writing, and page layout. The current report has 21 pages, including the focused algorithm section, expanded discussion, and dedicated Limitations section. Its PDF hash and numerical checks are recorded in [verification.json](evidence/verification.json).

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

## Focused algorithm section

The current Section 3 keeps its four-subsection explanation and original architecture figure unchanged on pages 4–5. Algorithm 1 now spans pages 6–7 with the complete mathematical procedure. The experimental setup begins on page 8. Body font size, margins, and the architecture asset are unchanged.

The figure carries the model dimensions and parameter counts. The text retains the Gaussian policy, GAE and return target, likelihood ratio, complete clipped actor objective, joint loss, and diagnostic definitions. It explains positive/negative advantage saturation, the equal initial actor gradient, and how clip, learning rate, and epochs interact. Critic variance reduction and the GAE tradeoff remain in concise prose. Initialization, normalization, and diagnostic aggregation are consolidated in the existing implementation table.

The standalone algorithm includes explicit Gaussian likelihood and entropy, GAE boundary masks, advantage standardization, clipped actor loss, critic targets and loss, gradient clipping, and Adam updates. These formulas appear in the procedure box, while the concise explanation retains its focus on PPO clipping. A forced break before the conclusion was removed to avoid a mostly empty page after repagination; the conclusion text is unchanged. Current checks are in [algorithm_box_review.json](evidence/algorithm_box_review.json); earlier reviews remain historical evidence.
