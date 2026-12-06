# Current presentation

The [native Google Slides](https://docs.google.com/presentation/d/12PMG29gd-y77a7cBq7rskVNhFI4bm8u6NR42OR4XC6c) is the editable presentation. It contains 25 main slides followed by 12 appendix slides.

- [PDF snapshot](google_slides.pdf)
- [Complete speaker notes](speaker_notes.md)
- [Rubric coverage and preservation review](../evidence/slides_rubric_revision_review.json)
- [Earlier paper alignment review](../evidence/slides_paper_alignment_review.json)

The native deck retains the looping GIFs. The PDF provides static previews. This update follows the paper's explicit environment and algorithm justifications at commit `20196a6fad96735c39efb712782e685c63e8dd46`.

| Page | Topic | Role |
|---|---|---|
| 1 | How much should PPO clip? | Introduction |
| 2 | One parameter, different outcomes | Research question and examples |
| 3 | LIBERO: benchmark and environment | Environment and task demonstrations |
| 4 | Why LIBERO? | Environment choice justification |
| 5 | The manipulation problem as an MDP | State, observations, actions, dynamics and objective |
| 6 | Visual PPO actor–critic | Model |
| 7 | Rewards for the two tasks | Separate task rewards |
| 8 | Why PPO? | Algorithm choice justification |
| 9 | PPO: the training algorithm | PPO training algorithm |
| 10 | From rewards to PPO updates | GAE, critic targets and joint actor–critic loss |
| 11 | What does clipping change? | Clipping mechanism |
| 12 | Eight clip values, 80 trained policies | Experiment protocol and seeds |
| 13 | Seen and unseen starts perform similarly | Initial-state check |
| 14 | 1. Performance is not monotonic | Finding 1: non-monotonic performance |
| 15 | Small clips can slow learning | Small-clip learning |
| 16 | Small clips: learning from reward | Small-clip reward evidence |
| 17 | Small clips: policy-update diagnostics | Small-clip diagnostics |
| 18 | Large updates can prevent learning | Large-clip behavior and diagnostics |
| 19 | 2. Different tasks favor different clips | Finding 2: task-dependent preferred clip |
| 20 | 3. Clip changes training reliability | Finding 3: training reliability |
| 21 | How training seeds take different paths | Seed learning trajectories |
| 22 | Early and final rankings can differ | Budget-dependent ranking |
| 23 | Progress can stop short of completion | Reward, completion and interaction cost |
| 24 | Limitations | Limitations |
| 25 | What we learned | Conclusion |
| 26 | Different best clips | Appendix |
| 27 | Low clip fraction can accompany failure | Appendix |
| 28 | Clip 0.01 (Z) | Appendix |
| 29 | Clip 0.025 (G) | Appendix |
| 30 | Clip 0.05 (F) | Appendix |
| 31 | Clip 0.1 (A) | Appendix |
| 32 | Clip 0.2 (B) | Appendix |
| 33 | Clip 0.3 (C) | Appendix |
| 34 | Clip 0.5 (E) | Appendix |
| 35 | Clip 1.0 (D) | Appendix |
| 36 | Fixed settings | Appendix |
| 37 | References & materials | Appendix |

## Rubric coverage

| Criterion | Visible content and supporting notes |
|---|---|
| Environment: choice justification | Page 4 explains why LIBERO, MuJoCo simulation, saved starts, official success checks, and contrasting drawer behaviors fit the study. |
| Environment: definition | Pages 3 and 5–7 cover the task demonstrations, MDP, observations, continuous actions, model and independent reward definitions. |
| Algorithm: choice justification | Page 8 explains continuous-action control, repeated policy updates, and why clipping is the study variable. |
| Algorithm: understanding | Pages 9–11 cover the training loop, GAE, return targets, actor and critic losses, and positive/negative-advantage clipping. Page 36 records fixed settings. |
| Results: performance, interpretation and limitations | Pages 12–25 cover protocol, initial-state evaluation, the full sweep, task and seed differences, diagnostic interpretation, budget effects, failure cases, limitations and conclusion. Pages 28–35 retain every configuration's curves. |
| Presentation and paper: clarity and completeness | The narration follows problem, rationale, method, experiments, results and conclusions. All 37 pages have speaker notes and the modified pages were visually checked. |
| Code | Page 37 links the code and describes reused SB3 components and project contributions in its notes. Code quality is assessed in the code repository. |
