# Paper requirements review

Reviewed on 2026-12-07 against the repository copies of the [formal instructions](data/course_requirements/RL_Fall_2026_Final_Project_Instructions.md) and [classroom notes](data/course_requirements/FinalProject-20260103.md).

## Content coverage

| Requirement | Location in the rewritten report |
|---|---|
| Environment choice justification | Section 1 has a dedicated **Environment choice justification** paragraph: LIBERO provides ready-built MuJoCo environments, demonstrations, robot sensors and objects, saved initial states, and official success checks. It also explains the contrasting coordination demands of drawer closing and opening. |
| Algorithm choice justification | Section 1 has a dedicated **Algorithm choice justification** paragraph: PPO supports a stochastic continuous-action policy, and clipping moderates reinforcement during repeated updates. This motivates studying how update size affects learning in the two manipulation tasks. |
| Environment definition and MDP | Section 2 defines the tasks, observations, actions, transition model, initial-state distribution, discount, rewards, and termination. It states the deterministic simulator transitions and separately defines the camera and robot-state observations available to the policy. |
| Algorithm understanding and pseudocode | Section 3 explains the Gaussian policy, GAE, clipping behavior, and joint optimization. Algorithm 1 gives the complete control flow in 17 numbered steps, with explicit likelihood ratios and actor/critic losses; detailed definitions are in the surrounding text and implementation table. |
| Fixed settings and hyperparameter comparison | Section 4 lists the eight clips, fixed PPO settings, task budgets, and five training seeds; Appendix B lists the four exact checkpoint steps for each task. Each task has a separate controlled comparison. |
| Mean and standard deviation over at least five training runs | Five seeds are used for every task/configuration. Section 4 defines aggregation; result tables and curve bands report sample SD across seeds. |
| Training and test reward together | Appendix C has all eight configuration figures. Each task's reward panel includes training, all-50-start evaluation, and the held-out 20-start subset. |
| Two sanity-check plots per configuration | Each task/configuration has approximate-KL and clip-fraction panels. Section 3.4 defines them; Appendix B records their aggregation, and Section 5 interprets them alongside performance. |
| Successful and unsuccessful settings | Section 5 compares opening at small, intermediate, and large clips, including 3.2%, 99.6%, and 0.4% mean success. Complete reward and diagnostic curves are in Appendix C. |
| Performance, interpretation, and algorithm limitations | Section 5 explains non-monotonic final performance, task-specific best observed clips, and seed reliability. Intermediate success and KL support the analysis of how clipping affects learning; all seven discussion figures appear in the main text, including a matched success/failure example. Section 6 summarizes task scope, fixed optimization settings, sample size, PPO's interaction and estimation limits, and physical transfer in two paragraphs. |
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

The front-section revision consolidates repeated prose while preserving all 15 numbered equations and the complete 17-line Algorithm 1. Environment and algorithm choice justifications remain separate paragraphs. The rewards retain separate formulas, success conditions, and intuitive examples. Section 2 gives the official task instructions and scene identifiers, replacing the repeated camera-observation figure. Exact checkpoint steps and training-curve aggregation appear in Appendix B. The report has 18 portrait pages; all numerical and reference checks pass. See [front_compaction_review.json](evidence/front_compaction_review.json).
