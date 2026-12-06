# Current presentation

The [native Google Slides](https://docs.google.com/presentation/d/12PMG29gd-y77a7cBq7rskVNhFI4bm8u6NR42OR4XC6c/edit) is the editable presentation. It contains 21 main slides followed by 12 appendix slides.

- [PDF snapshot](google_slides.pdf)
- [Complete speaker notes](speaker_notes.md)
- [Alignment and preservation review](../evidence/slides_paper_alignment_review.json)

The native deck retains the looping GIFs. The PDF provides static previews. The report comparison uses commit `0e423dc0ea4047f269e98d41d0d4d38108e3d8ca`.

| Page | Topic | Role |
|---|---|---|
| 1 | How much should PPO clip? | Introduction |
| 2 | One parameter, different outcomes | Research question and examples |
| 3 | LIBERO: benchmark and environment | Environment choice and task contrast |
| 4 | Visual PPO actor–critic | Model |
| 5 | Rewards for the two tasks | Separate task rewards |
| 6 | How PPO learns from interaction | PPO interaction and update loop |
| 7 | What does clipping change? | Clipping mechanism |
| 8 | Eight clip values, 80 trained policies | Experiment protocol and seeds |
| 9 | Seen and unseen starts perform similarly | Initial-state check |
| 10 | 1. Performance is not monotonic | Finding 1: non-monotonic performance |
| 11 | Small clips can slow learning | Small-clip learning |
| 12 | Small clips: learning from reward | Small-clip reward evidence |
| 13 | Small clips: policy-update diagnostics | Small-clip diagnostics |
| 14 | Large updates can prevent learning | Large-clip behavior and diagnostics |
| 15 | 2. Different tasks favor different clips | Finding 2: task-dependent preferred clip |
| 16 | 3. Clip changes training reliability | Finding 3: training reliability |
| 17 | How training seeds take different paths | Seed learning trajectories |
| 18 | Early and final rankings can differ | Budget-dependent ranking |
| 19 | Progress can stop short of completion | Reward, completion and interaction cost |
| 20 | Limitations | Limitations |
| 21 | What we learned | Conclusion |
| 22 | Different best clips | Appendix |
| 23 | Low clip fraction can accompany failure | Appendix |
| 24 | Clip 0.01 (Z) | Appendix |
| 25 | Clip 0.025 (G) | Appendix |
| 26 | Clip 0.05 (F) | Appendix |
| 27 | Clip 0.1 (A) | Appendix |
| 28 | Clip 0.2 (B) | Appendix |
| 29 | Clip 0.3 (C) | Appendix |
| 30 | Clip 0.5 (E) | Appendix |
| 31 | Clip 1.0 (D) | Appendix |
| 32 | Fixed settings | Appendix |
| 33 | References & materials | Appendix |
