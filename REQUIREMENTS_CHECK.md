# Paper requirements review

Reviewed on 2026-12-06 against the repository copies of the [formal instructions](data/course_requirements/RL_Fall_2026_Final_Project_Instructions.md) and [classroom notes](data/course_requirements/FinalProject-20260103.md).

## Content coverage

| Requirement | Location in the rewritten report |
|---|---|
| Introduction and choice justification | Section 1 motivates clipping-range sensitivity and explains the choice of PPO and LIBERO using ready-built environments, demonstrations, official success predicates, saved starts, and contrasting task coordination demands. |
| Environment definition and MDP | Section 2 defines the tasks, observations, actions, transition model, initial-state distribution, discount, rewards, and termination. It distinguishes deterministic simulator transitions from partial policy observations. |
| Algorithm understanding and pseudocode | Section 3 fits within three PDF pages including the architecture figure and pseudocode. It explains the Gaussian policy, critic/GAE, fixed rollout references, the complete clipped objective, positive/negative advantage behavior, and clip/learning-rate/epoch interactions. The joint loss and policy diagnostics connect these mechanisms to implementation. Algorithm 1 gives the complete training/evaluation loop. |
| Fixed settings and hyperparameter comparison | Section 4 lists the eight clips, fixed PPO settings, task budgets, checkpoints, and five training seeds. Each task has a separate controlled comparison. |
| Mean and standard deviation over at least five training runs | Five seeds are used for every task/configuration. Section 4 defines aggregation; result tables and curve bands report sample SD across seeds. |
| Training and test reward together | Appendix C has all eight configuration figures. Each task's reward panel includes training, all-50-start evaluation, and the held-out 20-start subset. |
| Two sanity-check plots per configuration | Each task/configuration has approximate-KL and clip-fraction panels. Section 3.4 defines them; Appendix B records their aggregation, and Section 5 interprets them alongside performance. |
| Successful and unsuccessful settings | Section 5 compares opening at small, intermediate, and large clips, including 3.2%, 99.6%, and 0.4% mean success. Complete reward and diagnostic curves are in Appendix C. |
| Performance, interpretation, and algorithm limitations | Section 5 analyzes the full sweep, task coordination, seed reliability, budget-dependent ranking, reward/completion, interaction cost, and held-out starts. Section 6 addresses PPO's interaction cost, exploration and value-estimation dependence, followed by task/reward scope, fixed optimization settings, statistical resolution, and physical transfer. |
| Conclusion | Section 7 summarizes the three findings and their implications for selecting a clipping range. |
| Existing code and AI assistance explained | Appendix B identifies reused libraries, project contributions, and Codex assistance. |

The study reports eight configurations on two tasks, totaling 80 policies. Each of the 16 task/configuration conditions has one reward panel and two diagnostic panels. The eight figures retain the historical experiment letters and contain all 48 panels.

## Verification

The [report verifier](scripts/verify_report.py) checks imported evidence hashes, all 80 final seed outcomes, group statistics, learning curves, plot scales, citations, and the compiled PDF. Current results and the PDF hash are recorded in [verification.json](evidence/verification.json). The rewrite preserves the experiment data and figures; the seven-part writing and content plan is reviewed in [REWRITE_PLAN_REVIEW.md](REWRITE_PLAN_REVIEW.md), with the detailed prose and page-layout record in [report_rewrite_review.json](evidence/report_rewrite_review.json).

## Related deliverables

The code deliverable is the [submission-eight-clips branch](https://github.com/LewisZZZ-Zhang/rl_project/tree/submission-eight-clips), and the presentation is the [native Google Slides deck](https://docs.google.com/presentation/d/12PMG29gd-y77a7cBq7rskVNhFI4bm8u6NR42OR4XC6c/edit). This review covers the paper rewrite; earlier code and presentation checks remain in the dated evidence files. Team participation and delivery to the course are separate submission requirements.

The expanded discussion and environment rationale were checked against official sources and the saved group results; see [discussion_expansion_review.json](evidence/discussion_expansion_review.json).

The expanded algorithm equations were checked against the pinned project source and SB3 2.4.1, including numerical checks of clipping gradients, timeout bootstrapping, Gaussian likelihood/entropy, and Adam updates; see [algorithm_expansion_review.json](evidence/algorithm_expansion_review.json).

The algorithm-understanding follow-up adds design reasoning beside the equations and links algorithmic limitations to the recorded failures. The baseline identity, GAE endpoint formulas, and identical initial actor gradients across clip values are reviewed in [algorithm_understanding_review.json](evidence/algorithm_understanding_review.json).

The latest revision condenses the algorithm to four subsections across pages 4–6, preserving the clipping mechanism, critic/GAE rationale, update schedule, diagnostics, and pseudocode. General derivations and repeated model descriptions were removed; initialization and normalization details are in the existing appendix table. See [algorithm_focus_review.json](evidence/algorithm_focus_review.json).
