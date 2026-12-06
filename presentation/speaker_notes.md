# PPO clipping range — presentation script

Native deck: https://docs.google.com/presentation/d/12PMG29gd-y77a7cBq7rskVNhFI4bm8u6NR42OR4XC6c

25 main slides and one reference page. Target: **10 minutes**, with a **9:45 slide schedule and 15-second delivery buffer**. The script has 1,044 words (approximately 1,057 spoken-word equivalents, including spelled-out acronyms). At 125 words per minute, speech takes about 8:27; the remaining scheduled time allows pointing, pauses and transitions. Timing is an estimate, not a recorded rehearsal.

GIFs play during narration. Each page separates the spoken script from visual cues and sources. The reference page is available for questions and has no scheduled speech.

| Section | Pages | Time |
|---|---|---|
| Introduction, environment, method and protocol | 1–13 | 3:30 |
| Results and discussion | 14–23 | 5:35 |
| Limitations and conclusion | 24–25 | 0:40 |
| Delivery buffer | — | 0:15 |
| **Total** | | **10:00** |

## 1. How much should PPO clip?

TIMING
00:00–00:08 · 8 seconds

SPEAKER SCRIPT
Our project asks how PPO clipping affects learning in visual robot manipulation.

VISUAL CUE (not spoken)
Introduce the research question; advance promptly.

SOURCES (not spoken)
Paper: relevant task, method or results section.

## 2. One parameter, different outcomes

TIMING
00:08–00:28 · 20 seconds

SPEAKER SCRIPT
Both settings use the same architecture and budget. Opening success rises from about three to seventy-eight percent. These videos illustrate failed and successful behavior; the full curve shows that larger clips eventually hurt again.

VISUAL CUE (not spoken)
Let both GIFs play while speaking; point to the rates and then the curve.

SOURCES (not spoken)
data/final_groups.csv; opening success profile and original rollout files. The displayed episodes use different seeds and initial states, as labeled on the slide.

## 3. LIBERO: benchmark and environment

TIMING
00:28–00:43 · 15 seconds

SPEAKER SCRIPT
MuJoCo simulates physics, robosuite supplies the robot, and LIBERO defines the tasks. These dataset demonstrations show closing as a direct push, while opening requires approach, contact and pulling.

VISUAL CUE (not spoken)
Let the demonstration GIFs play while naming the two behaviors.

SOURCES (not spoken)
Paper Sections 1–2; https://github.com/Lifelong-Robot-Learning/LIBERO ; https://robosuite.ai/

## 4. Why LIBERO?

TIMING
00:43–00:58 · 15 seconds

SPEAKER SCRIPT
We choose LIBERO for mature simulation, ready-built scenes, demonstrations, saved starts and official success checks. Its task collection lets us compare coordination demands under controlled evaluation.

VISUAL CUE (not spoken)
Emphasize controlled evaluation; leave the detailed list on screen.

SOURCES (not spoken)
Paper Section 1, Environment choice justification; Section 2; LIBERO and MuJoCo references.

## 5. The manipulation problem as an MDP

TIMING
00:58–01:13 · 15 seconds

SPEAKER SCRIPT
Simulator dynamics are deterministic given full state and action. Our policy uses images and robot measurements to output seven continuous commands. Training randomness comes from initialization and sampled interactions.

VISUAL CUE (not spoken)
Point to transition, observation and action; do not read the whole table.

SOURCES (not spoken)
Paper Sections 2.1–2.3 and Appendix B; sections/environment.tex.

## 6. Visual PPO actor–critic

TIMING
01:13–01:28 · 15 seconds

SPEAKER SCRIPT
A frozen encoder processes both cameras. Trainable projections combine their features with robot measurements. Separate actor and critic networks predict actions and future reward, and both train the projections.

VISUAL CUE (not spoken)
Trace the diagram once from images to actor and critic.

SOURCES (not spoken)
Paper Sections 2.2 and 3.1; figures/actor_critic_architecture.pdf.

## 7. Rewards for the two tasks

TIMING
01:28–01:48 · 20 seconds

SPEAKER SCRIPT
Closing rewards the gain in closing progress, minus a step penalty. Opening rewards the gain in opening progress, minus a step penalty, plus a discounted change in handle proximity. Official success checks whether the task finishes.

VISUAL CUE (not spoken)
Point to each task's complete reward; leave coefficients and thresholds on screen.

SOURCES (not spoken)
Paper Section 2.3; sections/environment.tex.

## 8. Why PPO?

TIMING
01:48–02:03 · 15 seconds

SPEAKER SCRIPT
PPO supports continuous actions and moderates repeated updates through clipping. This gives us an explicit parameter for studying how much policy change helps coordinated manipulation.

VISUAL CUE (not spoken)
State the algorithm choice and its connection to the research question.

SOURCES (not spoken)
Paper Section 1, Algorithm choice justification; Section 3; Schulman et al., Proximal Policy Optimization Algorithms, 2017.

## 9. Algorithm 1. Visual PPO-Clip

TIMING
02:03–02:15 · 12 seconds

SPEAKER SCRIPT
We collect a rollout, estimate advantages and return targets, then repeatedly update actor and critic on that batch. The updated policy collects fresh experience.

VISUAL CUE (not spoken)
Follow the outer collect–update loop; point to the purple clipped actor loss. Explain the flow without reading each pseudocode line.

SOURCES (not spoken)
Paper Section 3 and Algorithm 1; Section 4; Appendix B.

## 10. From rewards to PPO updates

TIMING
02:15–02:30 · 15 seconds

SPEAKER SCRIPT
The critic predicts future reward. GAE compares outcomes with critic predictions to estimate each action’s advantage. The actor uses these advantages; the critic fits return targets.

VISUAL CUE (not spoken)
Explain the roles; do not read or derive the equations.

SOURCES (not spoken)
Paper Sections 3.2–3.4 and Algorithm 1; sections/method.tex; Schulman et al., Generalized Advantage Estimation, 2015.

## 11. What does clipping change?

TIMING
02:30–02:50 · 20 seconds

SPEAKER SCRIPT
The ratio compares current and rollout action probabilities. Clipping stops rewarding further increases for good actions above one plus epsilon, and decreases for poor actions below one minus epsilon. Smaller epsilon reaches these plateaus sooner.

VISUAL CUE (not spoken)
Point to the two plateaus; distinguish the positive and negative cases.

SOURCES (not spoken)
Paper Section 3.3–3.4; https://spinningup.openai.com/en/latest/algorithms/ppo.html

## 12. Eight clip values, 80 trained policies

TIMING
02:50–03:15 · 25 seconds

SPEAKER SCRIPT
Eight clips, two tasks and five seeds give eighty policies. Within each task, architecture, reward, budget and optimization settings stay fixed. Seeds change initialization, actions, starting states and minibatch order. Every policy is evaluated without updates on the same fifty starts.

VISUAL CUE (not spoken)
State the controlled comparison and evaluation protocol once.

SOURCES (not spoken)
Paper Section 4; data/protocol and data/final_per_seed.csv.

## 13. Seen and unseen starts perform similarly

TIMING
03:15–03:30 · 15 seconds

SPEAKER SCRIPT
Training uses thirty starts and holds out twenty. Success is generally similar across both subsets: strong policies also handle unseen starts. We therefore focus on learning the task itself.

VISUAL CUE (not spoken)
Point to the similar columns, then move into the results.

SOURCES (not spoken)
Paper Section 5.1 and Table 4; tables/initial_state_split.tex; data/final_groups.csv.

## 14. 1. Performance is not monotonic

TIMING
03:30–04:00 · 30 seconds

SPEAKER SCRIPT
Performance is not monotonic: both tasks have a strong middle region and weaker extremes. Opening has a sharp peak, while closing tolerates a wider range. This suggests a balance between reinforcing useful discoveries and maintaining the actions needed for complete behavior. We can examine that balance through the learning curves and policy diagnostics.

VISUAL CUE (not spoken)
Trace each success profile; pause on the different shapes.

SOURCES (not spoken)
Paper Section 5.2; figures/final_success.pdf; data/final_groups.csv.

## 15. Small clips can slow learning

TIMING
04:00–04:30 · 30 seconds

SPEAKER SCRIPT
At the smallest clip, opening stays at zero success until the final checkpoint. Wider small clips start learning earlier, and their KL curves show larger policy changes. Narrow clipping reinforces useful actions more conservatively. Because opening requires approach, contact and pulling to work together, slower improvement in these stages delays the complete behavior within our training budget.

VISUAL CUE (not spoken)
Point from the late success curve to the low-KL curve.

SOURCES (not spoken)
Paper Section 5.2; figures/discussion/small_updates.pdf; data/curves/Z-open, G-open and F-open.

## 16. Small clips: learning from reward

TIMING
04:30–04:50 · 20 seconds

SPEAKER SCRIPT
The reward curves support this explanation. At the smallest clip, training and evaluation returns remain low; with a slightly wider clip, both improve. The policy turns more of its experience into useful drawer progress.

VISUAL CUE (not spoken)
Compare the two reward panels; avoid rereading all legends.

SOURCES (not spoken)
figures/config_z.pdf; figures/config_g.pdf; data/final_groups.csv.

## 17. Small clips: policy-update diagnostics

TIMING
04:50–05:15 · 25 seconds

SPEAKER SCRIPT
Approximate KL measures policy change; clip fraction counts likelihood ratios outside the interval. The smaller clip has higher clip fraction but lower KL. Its narrower threshold is reached more often, while updates remain conservative. Reward and success tell us whether those updates actually help.

VISUAL CUE (not spoken)
Compare both diagnostics and link them to the preceding reward result.

SOURCES (not spoken)
Paper Sections 3.4 and 5.2; data/curves/Z-open and G-open.

## 18. Large updates can prevent learning

TIMING
05:15–05:55 · 40 seconds

SPEAKER SCRIPT
At the largest clip, opening almost never succeeds, although the policy changes extensively. Final KL is roughly three, compared with about zero point zero three at the successful setting. Wide clipping allows strong reinforcement during repeated updates. The same network controls approach, contact and pulling, so aggressive updates can also alter preparation needed for later movements. High KL and persistently low success point to overly aggressive learning for this coordinated task.

VISUAL CUE (not spoken)
Point to near-zero success and then the large KL fluctuations. Allow a short pause before the interpretation.

SOURCES (not spoken)
Paper Section 5.2; figures/discussion/large_updates.pdf; data/curves/D-open and F-open.

## 19. 2. Different tasks favor different clips

TIMING
05:55–06:50 · 55 seconds

SPEAKER SCRIPT
The best observed clip is zero point five for closing, but zero point zero five for opening. An effective push can accomplish much of closing, so reinforcing it strongly can help. Opening needs approach, contact and pulling to cooperate. In recorded behavior, the robot first opens the drawer slightly, then repositions its hand to continue pulling. Gradual updates can preserve preparation while later actions improve. Consistent with this interpretation, the smaller clip produces strong opening across every seed, while the larger value leaves some seeds weak. These task settings therefore favor different scales of policy improvement.

VISUAL CUE (not spoken)
Compare the task curves, then explain the push-versus-coordination interpretation. Give this central finding time.

SOURCES (not spoken)
Paper Section 5.3; figures/discussion/task_learning.pdf; evidence/discussion_evidence.json.

## 20. 3. Clip changes training reliability

TIMING
06:50–07:30 · 40 seconds

SPEAKER SCRIPT
At clip zero point zero two five, four seeds learn strong policies and one fails every evaluation. The mean is seventy-seven point six percent, although those four strong runs alone average ninety-seven percent. At zero point zero five, every seed finishes near perfect success. Other intermediate settings also mix strong and weak policies, while the extreme opening settings are uniformly poor. Reliability therefore concerns whether a new training run consistently learns the task.

VISUAL CUE (not spoken)
Point to the failed seed at clip 0.025, then the consistently strong column at 0.05.

SOURCES (not spoken)
Paper Section 5.4; figures/seed_reliability.pdf; data/final_per_seed.csv.

## 21. How training seeds take different paths

TIMING
07:30–07:55 · 25 seconds

SPEAKER SCRIPT
One seed stays at zero throughout training, while all seeds eventually succeed at the stronger setting. Early initialization and action sampling produce different experiences. Updating the policy changes the next experience, which can amplify those differences. Clipping influences how strongly this feedback develops.

VISUAL CUE (not spoken)
Follow the failed trajectory and then the five converging trajectories.

SOURCES (not spoken)
Paper Section 5.4; figures/discussion/seed_learning.pdf; data/curves/G-open and F-open.

## 22. Early and final rankings can differ

TIMING
07:55–08:30 · 35 seconds

SPEAKER SCRIPT
Clip zero point five leads early, but zero point zero five finishes much higher. At the second checkpoint, success is roughly fifty-four versus six percent; by the end, roughly seventy-two versus almost one hundred. A wider interval can improve quickly, while gradual updates take longer to develop coordination. Early results would select a different clip. The intended training budget therefore matters.

VISUAL CUE (not spoken)
Point first to the early ranking, then to the final reversal.

SOURCES (not spoken)
Paper Section 5.5; figures/slides/budget_ranking.png; data/curves/F-open and E-open.

## 23. Progress can stop short of completion

TIMING
08:30–09:05 · 35 seconds

SPEAKER SCRIPT
These episodes share the same seed and starting state. One succeeds in thirty-four actions; the other earns positive reward for substantial drawer progress but times out. Reward measures useful intermediate behavior, while official success measures completion. Aggregate returns can improve without raising success, while reliable completion also avoids long timeouts. We need both measures to understand what the policy learns and whether it finishes.

VISUAL CUE (not spoken)
Let the GIFs run during the explanation; point to the completed versus incomplete drawer.

SOURCES (not spoken)
Paper Section 5.6 and Table 5; evidence/frame_provenance.json; original evaluation state30 videos and summaries.

## 24. Limitations

TIMING
09:05–09:25 · 20 seconds

SPEAKER SCRIPT
Our conclusions concern two task settings under fixed optimization choices and budgets. Five seeds and four checkpoints reveal broad trends. Broader tasks and physical robots require further evaluation; PPO still depends on exploration and critic accuracy.

VISUAL CUE (not spoken)
State the main scope and algorithm limitations without reading every bullet.

SOURCES (not spoken)
Paper Section 6.

## 25. What we learned

TIMING
09:25–09:45 · 20 seconds

SPEAKER SCRIPT
Clipping performance is non-monotonic, the best observed value depends on the task, and average success can hide failed training runs. Choose clip using task completion and consistency across seeds, measured at the training budget you intend to use.

VISUAL CUE (not spoken)
Close on the recommendation; hold the conclusion slide before questions.

SOURCES (not spoken)
Paper Section 7; all eight configurations and five training seeds per task.

## 26. References & materials

TIMING
Reference page · no scheduled speech within the 10-minute presentation.

PRESENTER NOTE (not spoken)
Keep the conclusion visible for the closing statement. This page provides references, paper/code links and recorded materials for questions. The project uses SB3's PPO update; our code supplies the task interface, continuous rewards, visual projections, experiment execution, evaluation and analysis. Codex assisted coding and report preparation.

SOURCES (not spoken)
Paper references and Appendix B.
