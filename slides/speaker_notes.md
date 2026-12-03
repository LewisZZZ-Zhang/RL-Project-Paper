# Ten-minute presentation notes

These notes accompany `slides.pdf`. Suggested timings total 10 minutes. Assign the sections among the actual team members before presenting; no unprovided member names or contributions have been invented. Every member should participate, as required by the course. These are preparation materials, not a recording of a presentation.

| Slide | Time | Main point |
|---|---:|---|
| 1 | 0:20 | Introduce the question: how much should PPO clip in visual manipulation? |
| 2 | 0:45 | Hold the model and reward fixed within each task; compare A/B and add C as an extension. We examine stability rather than cherry-picking a successful policy. |
| 3 | 0:55 | Explain the two views and the eight robot features. The output is seven end-effector/gripper commands, not joint-angle targets. Distinguish simulator MDP state from the agent's partial observation. |
| 4 | 1:00 | Explain progress increments and the small per-action time cost. Opening also needs a handle potential. The simulator supplies reward information that is not given to the policy. Do not claim this is a general reward solution. |
| 5 | 0:50 | Walk through frozen ResNet, spatial pooling, two projections, concatenation, and the separate actor/critic. Distinguish image pretraining from BC. |
| 6 | 1:10 | Explain the probability ratio, advantage, clipping, and critic loss. One rollout has 4096 samples; ten passes with batch512 produce 80 optimizer steps. Clip does not enforce a hard KL limit. |
| 7 | 0:55 | Explain 80 independent policies, fixed budgets and checkpoints, 50 evaluation trials, and the 30/20 initial-state split. Our uncertainty unit is the training seed. |
| 8 | 0:55 | Closing is similar for A/B/C; Z/D reduce the mean and increase seed variation. Opening favors 0.05 (F) (99.6%); closing favors 0.5 (E) (97.6%) by observed means. E has a zero-success opening seed; F closes at89.2%. A is not perfect either. Avoid claiming significance from five seeds. |
| 9 | 1:00 | Larger clip can have higher reward earlier but a worse endpoint. Approximate KL rises with clip; clip fraction uses a different interval for each group. Neither alone diagnoses failure. Open the paper's panels if questions require detail. |
| 10 | 0:55 | Compare the same held-out initial state. A completes in34 actions; C stops short after400 despite positive shaped reward. Official success and return answer different questions. |
| 11 | 0:55 | Summarize limited seeds, task-specific rewards, partial observation, fixed initial-state test, and wall-time confounds. The lesson is to combine reward, task completion, diagnostics, and repeated runs. |
| 12 | 0:20 | Acknowledge external code and AI assistance; point to the fixed experiment commit, data, and audit trail. |

Possible questions:

- **Why not train both tasks with one model?** This study isolates PPO clipping within a fixed single-task setup; task-sharing and language were outside the formal comparison.
- **Why does a larger clip not always help?** It allows different surrogate updates, but final behavior depends on optimization and exploration. Our diagnostics support an interpretation of larger updates, not proof of a unique failure mechanism.
- **Is the 50-state score all generalization?** No. Thirty states are from the training pool; twenty are held out and reported separately.
- **Does continuous reward guarantee learning?** No. It may give no progress signal before contact, and partial progress can yield positive return without success.
- **Did test-time rewards update the policy?** No. Policy parameters and observation-normalization statistics were frozen and checked.

Supplementary result: 0.01 (Z) and 1.0 (D) were added after ABC at the teacher's request. Opening averages fall to3.2% and0.4%; the relationship is not simply smaller-is-better. All50runs use the same core training implementation.

Final extension: E/F were requested after the five-group sweep, using the same seeds and non-clip settings. Do not present the eight-value search as jointly preregistered or its best means as statistically significant.

G extension: clip0.025 gives closing80.4%±21.2 and opening77.6%±43.4 percentage points. Opening seed counts48/50/49/47/0 show that a stronger mean than0.01 can coexist with complete failure. This point was chosen after seven groups; it does not precisely locate a transition or establish significance.
