# Current presentation

The [native Google Slides](https://docs.google.com/presentation/d/12PMG29gd-y77a7cBq7rskVNhFI4bm8u6NR42OR4XC6c) is the editable presentation. It contains **25 main slides and one reference page**. The 10-minute script gives most of the time to results and discussion; method pages explain the essential ideas briefly.

- [PDF snapshot](google_slides.pdf)
- [Algorithm-page verification](../evidence/slides_algorithm_revision_review.json)
- [Timed English speaker notes](speaker_notes.md)
- [Timing and preservation review](../evidence/slides_ten_minute_review.json)
- [Earlier rubric coverage review](../evidence/slides_rubric_revision_review.json)

The native deck retains the looping GIFs; the PDF provides static previews. The main pages and their order are unchanged. Eleven appendix-only pages—two summary tables, eight configuration curve sheets and one settings page—were removed from the presentation. The paper retains its full appendix.

## Ten-minute schedule

The planned page time totals **9:45**, plus **0:15** for delivery variation. Speech is estimated at 125 words per minute; page allocations also include pauses and pointing. GIFs run during narration. Pages 14–23 receive **5:35** for the findings and their interpretation. The reference page is available for questions.

| Page | Topic | Time | Cumulative window |
|---|---|---|---|
| 1 | How much should PPO clip? | 8 s | 0:00–0:08 |
| 2 | One parameter, different outcomes | 20 s | 0:08–0:28 |
| 3 | LIBERO: benchmark and environment | 15 s | 0:28–0:43 |
| 4 | Why LIBERO? | 15 s | 0:43–0:58 |
| 5 | The manipulation problem as an MDP | 15 s | 0:58–1:13 |
| 6 | Visual PPO actor–critic | 15 s | 1:13–1:28 |
| 7 | Rewards for the two tasks | 20 s | 1:28–1:48 |
| 8 | Why PPO? | 15 s | 1:48–2:03 |
| 9 | Algorithm 1. Visual PPO-Clip | 12 s | 2:03–2:15 |
| 10 | From rewards to PPO updates | 15 s | 2:15–2:30 |
| 11 | What does clipping change? | 20 s | 2:30–2:50 |
| 12 | Eight clip values, 80 trained policies | 25 s | 2:50–3:15 |
| 13 | Seen and unseen starts perform similarly | 15 s | 3:15–3:30 |
| 14 | 1. Performance is not monotonic | 30 s | 3:30–4:00 |
| 15 | Small clips can slow learning | 30 s | 4:00–4:30 |
| 16 | Small clips: learning from reward | 20 s | 4:30–4:50 |
| 17 | Small clips: policy-update diagnostics | 25 s | 4:50–5:15 |
| 18 | Large updates can prevent learning | 40 s | 5:15–5:55 |
| 19 | 2. Different tasks favor different clips | 55 s | 5:55–6:50 |
| 20 | 3. Clip changes training reliability | 40 s | 6:50–7:30 |
| 21 | How training seeds take different paths | 25 s | 7:30–7:55 |
| 22 | Early and final rankings can differ | 35 s | 7:55–8:30 |
| 23 | Progress can stop short of completion | 35 s | 8:30–9:05 |
| 24 | Limitations | 20 s | 9:05–9:25 |
| 25 | What we learned | 20 s | 9:25–9:45 |
| 26 | References & materials | — | For questions |

## Rubric coverage

| Criterion | Visible content and supporting notes |
|---|---|
| Environment: choice justification | Page 4 explains why LIBERO, MuJoCo simulation, saved starts, official success checks and contrasting drawer behaviors fit the study. |
| Environment: definition | Pages 3 and 5–7 cover task demonstrations, the MDP, observations, continuous actions, model and separate reward definitions. |
| Algorithm: choice justification | Page 8 connects continuous control and moderated policy updates to the clipping study. |
| Algorithm: understanding | Page 9 presents Algorithm 1 with explicit rollout and minibatch loops, GAE, likelihood ratios, the clipped actor loss, value loss and Adam update. Pages 10–11 explain value/advantage estimation and clipping for positive and negative advantages. The scripts explain these roles without reading the equations aloud. |
| Results: performance, interpretation and limitations | Pages 12–25 cover protocol, initial-state evaluation, the sweep, task and seed differences, diagnostics, budget effects, failure cases, limitations and conclusion. |
| Presentation and paper: clarity and completeness | The presentation moves from problem and method to evidence and interpretation. The scripts include cumulative timings and visual cues. |
| Code | Page 26 links the code and explains the SB3 reuse and project contributions in its notes. Code quality is assessed in the code repository. |
