# PPO clipping range — presentation script

Native deck: https://docs.google.com/presentation/d/12PMG29gd-y77a7cBq7rskVNhFI4bm8u6NR42OR4XC6c

25 main slides and 12 appendix slides. Speaker scripts are separate from backup details and sources.

## 1. How much should PPO clip?

SPEAKER SCRIPT
We study how much PPO should change its policy when learning visual robot manipulation. We vary its clipping range and examine task success, learning speed, and consistency across training runs. I will start with the behavior this parameter produces.

## 2. One parameter, different outcomes

SPEAKER SCRIPT
These opening policies use the same architecture and training budget. At clip 0.01, mean success is 3.2 percent; at 0.025, it is 77.6 percent. The two videos illustrate ineffective movement and successful opening. Each reported mean comes from five trained policies evaluated on the same 50 starting states.

The full curve shows that increasing clip eventually reduces performance again. Our question is therefore: how does clipping affect whether a task is learned, how quickly it is learned, and how consistently training succeeds? We investigate this across eight clip values and two tasks.

BACKUP DETAILS
the GIF repeats every 7 seconds. Both sides begin together at original speed (20 fps). Left: clip 0.01, seed 2203, start 0, first 7 seconds of a rollout that ultimately timed out at 400 actions. Right: clip 0.025, seed 2201, start 30, success at action 83; the final frame is held for approximately 2.8 seconds. These are illustrative examples from different seeds and initial states, not a matched-start comparison. Both use the final 786,432-step checkpoint. All camera views are retained; the left rollout is shortened. The aggregate curve and percentages use the unchanged five-seed, 50-start evaluation results. Clip values have equal categorical spacing; connecting lines are visual guides.

GIF: https://drive.google.com/file/d/1Gi4TdEPW_jiZ9PWNBi3-BgI9ftvo3cnO/view?usp=drivesdk
MP4 backup: https://drive.google.com/file/d/1ECfogUzCiQIHnQzpQL3JwH4L1CJtFyaV/view?usp=drivesdk

SOURCES
data/final_groups.csv; opening success profile and original rollout files. The displayed episodes use different seeds and initial states, as labeled on the slide.

## 3. LIBERO: benchmark and environment

SPEAKER SCRIPT
LIBERO provides the robot-manipulation tasks. MuJoCo simulates the physics, robosuite provides the robot and controller, and LIBERO defines the scenes, instructions and success conditions.

These are two successful demonstrations from its dataset. Closing progresses through a relatively direct push. Opening requires approaching the drawer, establishing contact and continuing to pull as it moves. The videos introduce the behaviors we want our policies to learn through online interaction.

This environment gives us ready-built scenes and a useful task contrast. The next slide explains why we selected it for the study.

BACKUP DETAILS
these are official LIBERO dataset demonstrations, shown only to introduce the tasks. Our PPO experiments do not train on these demonstrations. Closing uses KITCHEN_SCENE10_close_the_top_drawer_of_the_cabinet_demo.hdf5, data/demo_0 (71 frames). Opening uses KITCHEN_SCENE1_open_the_top_drawer_of_the_cabinet_demo.hdf5, data/demo_44 (89 frames). Both files contain 50 demonstrations and both selected episodes have final done=1 and reward=1. Images are read directly from obs/agentview_rgb and obs/eye_in_hand_rgb at native 128×128 resolution; each view is rotated 180 degrees to match the display orientation used elsewhere. All dataset frames are shown at the recorded control frequency of 20 Hz (1x speed), followed by a final-frame hold to make a six-second infinite loop. No generated actions or model rollouts are used on this page.

SOURCES
Paper Sections 1–2; https://github.com/Lifelong-Robot-Learning/LIBERO ; https://robosuite.ai/

## 4. Why LIBERO?

SPEAKER SCRIPT
We choose LIBERO for three practical reasons. First, it provides ready-built robot scenes on MuJoCo, an established physics engine for articulated robots and contact. The Panda arm, gripper, cameras and household objects give us a manipulation setting relevant to our interest in physical robots.

Second, the saved initial states support controlled comparisons, and the official task-success checks measure whether the task is completed. We use continuous reward to guide learning and official success to evaluate the outcome.

Third, LIBERO has 130 tasks and demonstration datasets. This gives us a broad collection from which to choose a useful contrast. Closing can progress through a relatively direct push. Opening requires approach, contact and continued pulling as the drawer moves. These different coordination demands motivate our comparison. We now define the control problem precisely.

BACKUP DETAILS
The demonstration GIFs introduce the tasks. Training in the reported experiments uses PPO interaction with the environment. Initial-state IDs 0–29 form the training pool; the evaluation protocol is described with the experimental setup. The physics, robot controller and task layers are MuJoCo, robosuite and LIBERO, respectively.

SOURCES
Paper Section 1, Environment choice justification; Section 2; LIBERO and MuJoCo references.

## 5. The manipulation problem as an MDP

SPEAKER SCRIPT
We formulate the simulator as a Markov decision process. Its full state contains robot and object positions and velocities, the controller state, and the drawer's initial position used by the reward. Given this state and an action, the simulator determines the next state. The policy receives two camera images and eight robot-state values.

The action has seven continuous components: three end-effector position increments, three orientation increments and one gripper command. A controller converts these commands into robot motion. Each transition earns the task reward, and PPO maximizes expected discounted reward with gamma 0.99.

Training starts each episode from a randomly selected state in the 30-state training pool. An attempt ends when LIBERO reports success or the policy reaches 400 actions. The dynamics are deterministic for a fixed full state and action; training varies through initialization, sampled actions, initial-state selection and minibatch order. Next is the model that maps observations to actions and value estimates.

BACKUP DETAILS
The MDP is (S, A, P, r, ρ0, γ), with deterministic P represented by s_next = f(s, a). The eight robot measurements are end-effector position (3), axis-angle orientation (3), and gripper finger positions (2). Control frequency is 20 Hz. Initialization uses ten steps with zero arm-motion commands and gripper command −1 before recording the initial drawer position. Success terminates the task; a time-limit truncation uses the final observation's critic value when estimating returns.

SOURCES
Paper Sections 2.1–2.3 and Appendix B; sections/environment.tex.

## 6. Visual PPO actor–critic

SPEAKER SCRIPT
The external and wrist-camera images pass through the same frozen ImageNet-pretrained ResNet-18. Each view produces 2,048 features, which a trainable projection compresses to 128. These two vectors are concatenated with eight robot-state values.

Separate actor and critic MLPs each have two hidden layers of 256 units. The actor predicts seven action means, with learned standard deviations; the critic predicts discounted future reward. Both losses train the visual projections. The model has 0.794 million trainable parameters.

The eight robot inputs are end-effector position, orientation, and two gripper positions. The seven outputs are position increments, orientation increments, and a gripper command. We sample commands during training and use the mean for evaluation. The next page defines the feedback used to learn these actions.

BACKUP DETAILS
Images are rendered at 256 × 256, rotated 180 degrees, resized to 224 × 224, and ImageNet-normalized. ResNet features use 2 × 2 pooling: 512 × 2 × 2 = 2,048 features per view. Projections: 2,048 → 128 each; fusion: 128 + 128 + 8 = 264. Actor: 264 → 256 → 256 → 7; critic: 264 → 256 → 256 → 1. Exact trainable count: 793,871. OSC_POSE executes bounded commands at 20 Hz. Maximum commanded increments are 0.05 m and 0.5 rad.

SOURCES
Paper Sections 2.2 and 3.1; figures/actor_critic_architecture.pdf.

## 7. Rewards for the two tasks

SPEAKER SCRIPT
For closing, progress measures how far the drawer has moved from its initial position toward the closed boundary. Each action earns the increase in that progress, minus 0.0001. This rewards useful pushing and favors shorter episodes. LIBERO marks success when the drawer coordinate exceeds zero.

For opening, progress measures movement toward minus 0.14 meters. Each action earns the progress increase, minus 0.0001, plus a discounted change in proximity to the handle, weighted by 0.25. The proximity term guides approach before the drawer starts moving. At successful termination, its next potential is set to zero. LIBERO marks success below minus 0.14 meters.

These are the rewards used by the PPO learning loop.

BACKUP DETAILS
q is the drawer joint coordinate in meters; q0 is measured after ten settling actions. Each progress p is clamped to [0,1]. Opening uses Φ = 1 / (1 + d / 0.10 m), where d is the distance from the gripper grasp center to the handle-bar center. The shaping term is 0.25 × (0.99 Φ_next − Φ_now). At timeout, the physical successor potential is retained and the critic value is bootstrapped.

SOURCES
Paper Section 2.3; sections/environment.tex.

## 8. Why PPO?

SPEAKER SCRIPT
We choose Proximal Policy Optimization for both the action space and the learning question. A stochastic continuous-action policy can represent the small changes in arm pose and gripper command required by these tasks. Sampling actions also provides exploration during training.

PPO repeatedly updates the actor and critic from a collected batch of experience. Its clipped objective moderates the incentive to reinforce the sampled actions too strongly during these repeated passes. That is useful for studying manipulation: improving the pull should work together with the approach and contact that make the pull possible.

The clipping range gives us an explicit parameter for this study. By varying it while holding the remaining settings fixed within each task, we can examine how the pace of policy improvement affects success and consistency across training seeds. We will now follow one complete PPO iteration, then examine the value estimates and the clipping objective.

BACKUP DETAILS
The actor is Gaussian, with seven learned standard deviations shared across observations. The critic estimates discounted future reward. The experiment changes epsilon; learning rate, number of optimization epochs, architecture and task reward remain fixed within each task. The rationale motivates the study; the measured task success and diagnostics determine which settings perform well.

SOURCES
Paper Section 1, Algorithm choice justification; Section 3; Schulman et al., Proximal Policy Optimization Algorithms, 2017.

## 9. PPO: the training algorithm

SPEAKER SCRIPT
This is one iteration of our PPO training algorithm. The actor observes the two camera images and robot measurements, samples seven continuous commands, and receives the next observation and reward after the environment executes them.

Eight parallel environments each collect 512 interactions, giving a rollout of 4,096 transitions. We store rewards together with the old policy's action log probabilities and value estimates. These stored quantities remain fixed while we optimize on that batch.

Next, GAE produces the advantages used by the actor and the return targets used by the critic. We shuffle the rollout into minibatches of 512 and make ten passes through it. Eight minibatches per pass give 80 Adam updates. Each update combines the clipped actor loss and the critic's value loss, weighted by 0.5.

The updated policy then collects fresh experience, and the cycle repeats until the task's training budget is reached. We save policies at four checkpoints and evaluate them with frozen weights and normalization. The next slide explains the advantages and return targets used in these updates.

BACKUP DETAILS
Algorithm 1 in the paper gives the complete pseudocode. The rollout policy samples Gaussian commands u; the environment executes clip(u, −1, 1), while PPO uses the original sampled commands and their stored log probabilities. Training updates only the visual projections, actor, critic and Gaussian log standard deviations; the ResNet encoder remains frozen. Adam learning rate is 0.0003. Gradients have maximum norm 0.5; entropy coefficient is zero. Evaluation uses bounded mean actions on the same 50 official starts.

SOURCES
Paper Section 3 and Algorithm 1; Section 4; Appendix B.

## 10. From rewards to PPO updates

SPEAKER SCRIPT
The critic predicts the discounted reward expected from an observation. We compare that prediction with the immediate reward plus the value of the next observation. Their difference is delta, the temporal-difference error.

Generalized advantage estimation, or GAE, combines these errors backward through the collected trajectory. The resulting advantage estimates whether an action performed better or worse than expected. This can carry credit from later drawer motion back to the approach and contact actions that prepared it. Gamma is 0.99 and lambda is 0.95.

Adding the advantage to the old value prediction gives the return target for the critic. The actor uses advantages standardized within each minibatch. The critic minimizes squared error to the return targets. Their joint loss is the negative clipped policy objective plus 0.5 times the value loss. Both update the shared visual projection layers; the two MLP heads remain separate and the visual encoder is frozen.

The boundary indicators handle the end of a trajectory. On success, b is zero because no further reward remains. A timeout uses the final observation's value. The indicator c stops the advantage recursion at an episode or rollout boundary. Next we examine exactly how epsilon changes the actor's clipped objective.

BACKUP DETAILS
A and R on this slide denote estimated advantage and return, corresponding to Â and R̂ in the paper. δ_t = r_t + γ b_t V_old(o_next) − V_old(o_t); A_t = δ_t + γλ c_t A_next; R_t = A_t + V_old(o_t). b is one except at success; c is one except at episode/rollout boundaries. Standardized actor advantage: Ã = (A − mean_batch(A)) / (sample_SD_batch(A) + 1e−8). The critic uses the unstandardized return target. Lclip is maximized; the implemented minimization loss is −Lclip + 0.5 E[(Vθ − R)^2]. Entropy coefficient is zero. Old log probabilities, old values and targets stay fixed throughout an iteration's optimization. Smaller lambda relies more on critic predictions; larger lambda uses more sampled future outcomes.

SOURCES
Paper Sections 3.2–3.4 and Algorithm 1; sections/method.tex; Schulman et al., Generalized Advantage Estimation, 2015.

## 11. What does clipping change?

SPEAKER SCRIPT
The actor maximizes the clipped objective Lclip shown here. The ratio rho compares a stored action's likelihood under the current policy with its likelihood under the policy that collected the rollout. The advantage estimates how much better or worse that action performed than expected; the actor uses its minibatch-standardized form, shown as Ã.

For positive advantage, increasing the action's likelihood improves the objective until the contribution becomes flat beyond one plus epsilon. For negative advantage, decreasing its likelihood helps until the contribution becomes flat below one minus epsilon. The objective continues to penalize reducing positive-advantage actions' likelihood or increasing that of negative-advantage actions.

A smaller epsilon reaches these plateaus sooner. A larger epsilon allows more reinforcement while the same batch is reused. Learning rate and the number of epochs also affect the updates; we hold them fixed. Approximate KL measures the resulting change in the action distribution. We now test how this mechanism affects learning.

BACKUP DETAILS
The plotted contribution is maximized. The implemented loss is its negative plus 0.5 times the critic's mean squared error. Entropy coefficient: zero. The plots illustrate advantages +1 and −1 at ε = 0.2. Other samples and critic updates to the shared visual projection layers can move individual likelihood ratios beyond the clipping thresholds. There is no target-KL early stop. Action bounds and gradient norm clipping have separate roles. For matched data and parameters, the initial ratio is one, so positive epsilon values have the same first actor gradient; later updates encounter different thresholds.

SOURCES
Paper Section 3.3–3.4; https://spinningup.openai.com/en/latest/algorithms/ppo.html

## 12. Eight clip values, 80 trained policies

SPEAKER SCRIPT
Eight clipping ranges, two tasks, and five training seeds give 80 independently trained policies. Within each task, the architecture, reward, learning rate, and training budget are fixed. Each task–clip–seed combination has its own weights. Runs with a matching task and seed begin from the same trainable initialization across clipping ranges.

The five seeds change weight initialization, initial-state sampling, action sampling, and minibatch order. As the policies change, they generate different later experience. Every saved policy is evaluated with frozen weights and normalization, using mean actions on the same 50 official starting states.

Final results use the full budgets: 249,856 transitions for closing and 786,432 for opening. Four checkpoints also show how learning develops. Before comparing clip values, we check the initial-state split.

BACKUP DETAILS
Seeds: 2201–2205; worker j uses run seed + j. Evaluation environment seed: 7. Closing checkpoints: 61,440 / 122,880 / 184,320 / 249,856. Opening checkpoints: 196,608 / 393,216 / 589,824 / 786,432. Success and return are averaged over trials within each seed, then equally over five seeds; dispersion is sample SD. Each episode has at most 400 policy actions after settling.

SOURCES
Paper Section 4; data/protocol and data/final_per_seed.csv.

## 13. Seen and unseen starts perform similarly

SPEAKER SCRIPT
Training samples from 30 saved initial states. The other 20 are reserved to check performance on unseen starts. For the strongest opening setting, success is 99.3 percent on training-pool starts and 100 percent on held-out starts. For the strongest closing setting, it is 97.3 and 98 percent.

The broader comparison is similar: fourteen of the sixteen task–clip settings differ by less than 2.7 percentage points between the subsets; the other two have higher held-out success. Successful policies therefore handle unseen starts within the same task scenes. We can now focus on task learning, using success over all 50 starts for the clipping comparisons.

BACKUP DETAILS
Training samples initial-state IDs 0–29 with replacement. Held-out IDs are 30–49. All-50 evaluation includes both subsets. The table shows means and sample SD across five training seeds. The two larger held-out-minus-training gaps are closing at 0.025 (+11.0 points) and 0.05 (+4.7 points).

SOURCES
Paper Section 5.1 and Table 4; tables/initial_state_split.tex; data/final_groups.csv.

## 14. 1. Performance is not monotonic

SPEAKER SCRIPT
The first finding is that performance is non-monotonic in the clipping range. Opening rises from 3.2 percent at 0.01 to 99.6 percent at 0.05, then falls to 0.4 percent at 1.0. Closing rises from 66.4 percent to its peak of 97.6 percent at 0.5, then falls to 75.2 percent at 1.0.

The dots show individual training seeds, and the diamonds show their means. Both tasks have a strong middle region, but opening has a sharper peak. Closing stays at or above 94 percent from 0.1 through 0.5.

This suggests a balance between reinforcing useful behavior and preserving actions that make it work. We first examine the small-clip end through success, reward, and policy diagnostics, then turn to the largest clip.

BACKUP DETAILS
The x-axis uses equally spaced tested clip values. Connecting lines guide the eye. These are final checkpoint results. Complete mean and sample-SD values are in the paper's numerical tables.

SOURCES
Paper Section 5.2; figures/final_success.pdf; data/final_groups.csv.

## 15. Small clips can slow learning

SPEAKER SCRIPT
For opening, clip 0.01 has zero success at the first three checkpoints and reaches only 3.2 percent at the end. At the third checkpoint, 0.025 has reached 14.4 percent and 0.05 has reached 64 percent. Final approximate KL rises across these settings: 0.0055, 0.0125, and 0.0287.

With narrow clipping, the objective plateaus after small favorable likelihood changes. Useful actions found in a rollout are reinforced conservatively. Because opening needs several compatible actions, slow improvement in approach or contact can delay the entire behavior. The combination of low KL and late success shows insufficient learning progress at 0.01 within this budget.

The reward curves give another view of this difference.

BACKUP DETAILS
Success connects the four measured checkpoint evaluations. KL shows logged policy-update diagnostics, with mean and sample SD across five training seeds. The fixed-budget interpretation follows the observed learning trajectories.

SOURCES
Paper Section 5.2; figures/discussion/small_updates.pdf; data/curves/Z-open, G-open and F-open.

## 16. Small clips: learning from reward

SPEAKER SCRIPT
These two panels compare opening at 0.01 and 0.025. At 0.01, both training and evaluation returns remain low. At 0.025, they improve substantially. Final mean evaluation return is about minus 0.504 versus plus 0.519.

The solid curve shows stochastic training returns; the dashed and dotted curves show the evaluation results defined earlier. Bands show variation across the five training seeds. Together with the success curves, this indicates that widening the clip from 0.01 to 0.025 helps the policy turn interaction into useful drawer progress. The next page shows the corresponding policy changes.

BACKUP DETAILS
Opening x-axis: 0–800k environment steps. Return y-axis: −1 to 1.5, shared with the other reward figures. Training returns are aggregated in 16,384-step bins; evaluations use four saved checkpoints. The dotted curve retains the evaluation-subset legend for completeness.

SOURCES
figures/config_z.pdf; figures/config_g.pdf; data/final_groups.csv.

## 17. Small clips: policy-update diagnostics

SPEAKER SCRIPT
Approximate KL measures how much the action distribution changes from the rollout policy. Clip fraction counts sampled likelihood ratios outside the selected interval. At 0.01, the final mean KL is about 0.0055; at 0.025, it is about 0.0125. The respective clip fractions are 86.7 and 77.8 percent.

The narrower interval encounters its thresholds more often and accompanies smaller policy changes. Read alongside reward and success, these diagnostics support the explanation of conservative learning at the smallest clip. Clip fraction uses a different threshold for each epsilon, so we interpret it together with KL and task performance.

The largest clip shows the opposite pattern: large changes with very weak opening.

BACKUP DETAILS
The figures show opening and use the same horizontal extent. The Z/G KL overlay has one shared y-axis covering both configurations. Diagnostic formulas: KL estimate = mean[exp(log-ratio) − 1 − log-ratio]; clip fraction = mean[abs(ratio − 1) > epsilon].

SOURCES
Paper Sections 3.4 and 5.2; data/curves/Z-open and G-open.

## 18. Large updates can prevent learning

SPEAKER SCRIPT
At clip 1.0, opening stays at zero success for the first three checkpoints and finishes at 0.4 percent. Yet its final approximate KL is 2.976, compared with 0.0287 at the successful 0.05 setting. The policy is changing extensively while successful opening remains rare.

Across ten epochs on each rollout, a wide interval allows strong reinforcement of actions that look advantageous in that batch. The same network serves approach, contact, and pulling observations, so those updates also change behavior needed at other stages. We interpret the large KL and persistently weak success as overly aggressive updating for this coordinated task.

The final clip fraction is only 8.5 percent. At epsilon one, its interval is zero to two, so the metric counts only ratios above two. Large likelihood decreases can remain inside that interval and still contribute strongly to KL. The successful 0.05 setting instead has a clip fraction of 73.2 percent. Performance and KL give those fractions their meaning.

We next compare the update settings preferred by the two tasks.

BACKUP DETAILS
The KL panel displays 0–10; values and uncertainty bands above 10 extend beyond the plotting area. Final logged values are five-seed means. The diagnostic table in the appendix reports the corresponding values together.

SOURCES
Paper Section 5.2; figures/discussion/large_updates.pdf; data/curves/D-open and F-open.

## 19. 2. Different tasks favor different clips

SPEAKER SCRIPT
The second finding is that the best observed clip differs between task settings. Closing reaches 97.6 percent at 0.5, compared with 89.2 percent at 0.05. Opening reaches 99.6 percent at 0.05, compared with 71.6 percent at 0.5. These are separately trained policies with the same architecture.

Closing receives progress feedback from pushing toward closure. Once an effective push is found, reinforcing it can improve a large part of the task. At the first closing checkpoint, 0.5 already reaches 74.4 percent, compared with 29.2 percent at 0.05.

Opening coordinates approach, contact, and continued pulling. Recorded behavior includes opening the drawer slightly, then repositioning the hand into the opening to move it further. GAE carries credit back to preparatory actions, and gradual updates can preserve them while later actions improve. At 0.05, opening's final KL is 0.0287 and all seeds reach 98 to 100 percent success. At 0.5, KL is 0.785 and some seeds remain weak.

This explains why the relatively direct closing behavior benefits from faster reinforcement, while opening favors a smaller update interval in our settings. The individual seeds now deserve a closer look.

BACKUP DETAILS
Closing and opening have different scenes, rewards, and training budgets. Within each task only clip varies across the matched settings. Final closing KL at clip 0.5 is 0.643. The opening ranking reversal is discussed separately on the budget page. Thin lines show individual seeds; thick lines show means.

SOURCES
Paper Section 5.3; figures/discussion/task_learning.pdf; evidence/discussion_evidence.json.

## 20. 3. Clip changes training reliability

SPEAKER SCRIPT
The third finding is that clip affects training reliability as well as average performance. At opening clip 0.025, the five policies succeed 48, 50, 49, 47, and zero times out of 50. The mean is 77.6 percent, but it combines four strong policies with a completely failed run. Those four strong runs alone average 97 percent.

At 0.05, the counts are 50, 50, 50, 49, and 50: every training seed learns a strong policy. Other intermediate opening settings also mix strong and weak runs, while both extremes perform poorly across all five seeds. Closing retains successful seeds at the extremes, but variation becomes much larger.

Reliability here means repeatedly learning a useful policy from a new training seed. The checkpoint trajectories show how these different outcomes develop.

BACKUP DETAILS
The heatmap includes all 80 trained policies. Closing sample SD is 38.2 percentage points at clip 0.01, 34.4 at 1.0, and 1.7 at 0.5.

SOURCES
Paper Section 5.4; figures/seed_reliability.pdf; data/final_per_seed.csv.

## 21. How training seeds take different paths

SPEAKER SCRIPT
On the left, at clip 0.025, seed 2205 stays at zero success at all four checkpoints. The other four seeds finish between 94 and 100 percent. On the right, at 0.05, learning starts at different times, but every seed finishes between 98 and 100 percent.

Initialization and sampled actions create different early experiences. PPO reinforces or suppresses actions from those experiences, and the resulting policy generates the next rollout. This feedback can amplify early differences between training runs. Clip controls how strongly each batch changes the policy.

The trajectories therefore explain why a high mean can hide unreliable training. They also raise a related question: would we choose the same clip if training stopped earlier?

BACKUP DETAILS
Each line contains four measured checkpoint evaluations. Matching task and seed use identical initial trainable weights across clipping configurations. Subsequent sampled trajectories diverge with the learned policies.

SOURCES
Paper Section 5.4; figures/discussion/seed_learning.pdf; data/curves/G-open and F-open.

## 22. Early and final rankings can differ

SPEAKER SCRIPT
Opening shows a clear ranking reversal. At 393,216 steps, clip 0.5 reaches 54.4 percent success while 0.05 reaches only 5.6 percent. At 589,824 steps, 0.05 takes the lead, 64 versus 58 percent. At the final checkpoint, the scores are 99.6 versus 71.6 percent.

A wider interval can exploit useful discoveries quickly. More gradual updates may need more rollouts to build the coordinated behavior, yet produce stronger final learning. Choosing at the second checkpoint would favor a different clip from choosing at the full budget.

This is why our recommendation includes the intended training budget. We should compare success and variation across seeds at the amount of interaction we can actually afford. The final behavior also helps us distinguish rewarded progress from completed tasks.

BACKUP DETAILS
The first checkpoint, 196,608 steps, gives 0.0 percent for clip 0.05 and 2.0 percent for 0.5. Thin lines show individual seeds; diamonds show means at the four measured checkpoints.

SOURCES
Paper Section 5.5; figures/slides/budget_ranking.png; data/curves/F-open and E-open.

## 23. Progress can stop short of completion

SPEAKER SCRIPT
These two opening episodes use the same seed and initial state. At clip 0.1, the policy succeeds in 34 actions and earns return 0.896. At 0.3, it reaches normalized drawer progress 0.889 and earns positive return 0.557, but reaches the 400-action limit before completing the task.

The reward credits useful progress along the way. Official success records whether the drawer crosses its target. The aggregate results make the same distinction: clips 0.2 and 0.3 both have 70.8 percent success, but their mean returns differ, at 0.490 and 0.579.

Completion also affects interaction cost. Opening at 0.05 averages 52.1 actions per attempt, compared with 140.8 at 0.025, including timeouts. Reliable task completion therefore improves both success and efficiency. Before concluding, we should state the scope of these findings.

BACKUP DETAILS
Both complete source episodes play at 3× speed in a 7.7-second loop, with final frames held until restart. Seed 2201; initial state 30; final checkpoint 786,432. Success at clip 0.1: 34 actions, return 0.8957655. Timeout at clip 0.3: 400 actions, return 0.5574195, final progress 0.8888755. Mean action counts include 400-action timeouts.

SOURCES
Paper Section 5.6 and Table 5; evidence/frame_provenance.json; original evaluation state30 videos and summaries.

## 24. Limitations

SPEAKER SCRIPT
Our study covers two drawer settings. It isolates clip within each task, while comparisons between tasks reflect their scenes, rewards, and training budgets together. The preferred values also depend on the fixed learning rate, rollout size, and epoch count.

Five seeds reveal important variation, and four checkpoints show broad learning trends. More runs and finer evaluation would give better estimates of rare failures and learning transitions.

PPO still depends on exploration and the accuracy of its critic, and it requires fresh environment interaction. Extending these findings to new manipulation tasks or physical robots will require broader evaluation, practical reward measurements, and robustness to sensing and control differences. Within this scope, the experiments support three clear conclusions.

BACKUP DETAILS
The study tests eight clipping values from 0.01 to 1.0. The reported preferred values are the highest observed means under the stated training settings.

SOURCES
Paper Section 6.

## 25. What we learned

SPEAKER SCRIPT
First, performance is non-monotonic in the clipping range: both tasks perform best away from the tested extremes. Second, the best observed value differs between task settings: 0.5 for closing and 0.05 for opening. Third, clip affects reliability across training seeds, so a high average can hide a failed training run.

The learning curves and diagnostics connect these outcomes to the pace and magnitude of policy changes. Early and final rankings can differ, and reward can improve before a task is completed. Our practical recommendation is to choose clip using task success and consistency across seeds at the intended training budget.

The appendix contains the numerical comparisons, full configuration curves, and implementation settings.

SOURCES
Paper Section 7; all eight configurations and five training seeds per task.

## 26. Different best clips

SPEAKER SCRIPT
This table reports final mean success and sample standard deviation across five seeds. Clip 0.05 reaches 89.2 ± 13.0 percent on closing and 99.6 ± 0.9 on opening. Clip 0.5 reaches 97.6 ± 1.7 and 71.6 ± 43.5 percent, respectively. The two task settings favor different observed values, and opening at 0.5 also has much greater variation.

SOURCES
Paper Tables 2–3; data/final_groups.csv.

## 27. Low clip fraction can accompany failure

SPEAKER SCRIPT
For opening, clip 0.05 combines 99.6 percent success with final KL 0.02875. Clip 1.0 combines 0.4 percent success with KL 2.976. Its clip fraction is lower because epsilon also changes the threshold used by that metric. At epsilon one, positive likelihood ratios exceed the interval only above two. Large decreases can still contribute substantially to KL.

BACKUP DETAILS
Values are means across five seeds at the final logged update. Approximate KL averages minibatch estimates from the final executed epoch; clip fraction averages across epochs.

SOURCES
Paper Section 5.2; data/curves/F-open and D-open.

## 28. Clip 0.01 (Z)

SPEAKER SCRIPT
These are the complete curves for clip 0.01, configuration Z. Closing is on the left and opening on the right. The rows show episode return, approximate KL, and clip fraction. Opening learns very slowly: final success is 3.2 percent, with small measured policy changes. Closing reaches 66.4 percent with large seed variation.

BACKUP DETAILS
Closing uses 0–250k environment steps; opening uses 0–800k. Reward uses −1 to 1.5 and clip fraction uses 0–100% across configurations. Each configuration has a KL y-range shared by its two task panels. Bands show the complete mean ± sample SD. Solid curves are training returns; dashed and dotted curves are the evaluation series defined earlier. Evaluation points are the four saved checkpoints.

SOURCES
figures/config_z.pdf; data/curves/Z-close and Z-open.

## 29. Clip 0.025 (G)

SPEAKER SCRIPT
These are the complete curves for clip 0.025, configuration G. Closing is on the left and opening on the right. The rows show episode return, approximate KL, and clip fraction. Opening improves to 77.6 percent, combining four strong policies with one failed run. Closing reaches 80.4 percent.

BACKUP DETAILS
Closing uses 0–250k environment steps; opening uses 0–800k. Reward uses −1 to 1.5 and clip fraction uses 0–100% across configurations. Each configuration has a KL y-range shared by its two task panels. Bands show the complete mean ± sample SD. Solid curves are training returns; dashed and dotted curves are the evaluation series defined earlier. Evaluation points are the four saved checkpoints.

SOURCES
figures/config_g.pdf; data/curves/G-close and G-open.

## 30. Clip 0.05 (F)

SPEAKER SCRIPT
These are the complete curves for clip 0.05, configuration F. Closing is on the left and opening on the right. The rows show episode return, approximate KL, and clip fraction. Opening achieves its highest observed mean, 99.6 percent, and all five seeds reach at least 98 percent. Closing reaches 89.2 percent.

BACKUP DETAILS
Closing uses 0–250k environment steps; opening uses 0–800k. Reward uses −1 to 1.5 and clip fraction uses 0–100% across configurations. Each configuration has a KL y-range shared by its two task panels. Bands show the complete mean ± sample SD. Solid curves are training returns; dashed and dotted curves are the evaluation series defined earlier. Evaluation points are the four saved checkpoints.

SOURCES
figures/config_f.pdf; data/curves/F-close and F-open.

## 31. Clip 0.1 (A)

SPEAKER SCRIPT
These are the complete curves for clip 0.1, configuration A. Closing is on the left and opening on the right. The rows show episode return, approximate KL, and clip fraction. Both tasks perform strongly: closing reaches 94.0 percent and opening reaches 91.6 percent.

BACKUP DETAILS
Closing uses 0–250k environment steps; opening uses 0–800k. Reward uses −1 to 1.5 and clip fraction uses 0–100% across configurations. Each configuration has a KL y-range shared by its two task panels. Bands show the complete mean ± sample SD. Solid curves are training returns; dashed and dotted curves are the evaluation series defined earlier. Evaluation points are the four saved checkpoints.

SOURCES
figures/config_a.pdf; data/curves/A-close and A-open.

## 32. Clip 0.2 (B)

SPEAKER SCRIPT
These are the complete curves for clip 0.2, configuration B. Closing is on the left and opening on the right. The rows show episode return, approximate KL, and clip fraction. Closing reaches 95.6 percent; opening reaches 70.8 percent. Read the returns alongside success to distinguish progress from completion.

BACKUP DETAILS
Closing uses 0–250k environment steps; opening uses 0–800k. Reward uses −1 to 1.5 and clip fraction uses 0–100% across configurations. Each configuration has a KL y-range shared by its two task panels. Bands show the complete mean ± sample SD. Solid curves are training returns; dashed and dotted curves are the evaluation series defined earlier. Evaluation points are the four saved checkpoints.

SOURCES
figures/config_b.pdf; data/curves/B-close and B-open.

## 33. Clip 0.3 (C)

SPEAKER SCRIPT
These are the complete curves for clip 0.3, configuration C. Closing is on the left and opening on the right. The rows show episode return, approximate KL, and clip fraction. Closing reaches 94.0 percent; opening reaches 70.8 percent. Opening has a higher mean return than at 0.2 despite the same mean success.

BACKUP DETAILS
Closing uses 0–250k environment steps; opening uses 0–800k. Reward uses −1 to 1.5 and clip fraction uses 0–100% across configurations. Each configuration has a KL y-range shared by its two task panels. Bands show the complete mean ± sample SD. Solid curves are training returns; dashed and dotted curves are the evaluation series defined earlier. Evaluation points are the four saved checkpoints.

SOURCES
figures/config_c.pdf; data/curves/C-close and C-open.

## 34. Clip 0.5 (E)

SPEAKER SCRIPT
These are the complete curves for clip 0.5, configuration E. Closing is on the left and opening on the right. The rows show episode return, approximate KL, and clip fraction. Closing achieves its highest observed mean, 97.6 percent. Opening leads early but finishes at 71.6 percent with substantial seed variation.

BACKUP DETAILS
Closing uses 0–250k environment steps; opening uses 0–800k. Reward uses −1 to 1.5 and clip fraction uses 0–100% across configurations. Each configuration has a KL y-range shared by its two task panels. Bands show the complete mean ± sample SD. Solid curves are training returns; dashed and dotted curves are the evaluation series defined earlier. Evaluation points are the four saved checkpoints.

SOURCES
figures/config_e.pdf; data/curves/E-close and E-open.

## 35. Clip 1.0 (D)

SPEAKER SCRIPT
These are the complete curves for clip 1.0, configuration D. Closing is on the left and opening on the right. The rows show episode return, approximate KL, and clip fraction. Opening reaches only 0.4 percent despite large KL. Closing reaches 75.2 percent with high seed variation.

BACKUP DETAILS
Closing uses 0–250k environment steps; opening uses 0–800k. Reward uses −1 to 1.5 and clip fraction uses 0–100% across configurations. Each configuration has a KL y-range shared by its two task panels. Bands show the complete mean ± sample SD. Solid curves are training returns; dashed and dotted curves are the evaluation series defined earlier. Evaluation points are the four saved checkpoints.

SOURCES
figures/config_d.pdf; data/curves/D-close and D-open.

## 36. Fixed settings

SPEAKER SCRIPT
Each rollout contains 4,096 transitions, collected by eight environments. We use Adam with learning rate 0.0003, minibatches of 512, and ten epochs, giving 80 optimizer steps per rollout. The discount is 0.99 and GAE lambda is 0.95. The total loss combines the clipped actor loss with half the critic's mean squared error. Evaluation uses the deterministic mean action, with a 400-action episode limit.

BACKUP DETAILS
Entropy coefficient is zero; maximum gradient norm is 0.5. Value clipping and target-KL early stopping are disabled. True success is terminal; timeout uses the final observation for value bootstrapping.

SOURCES
Paper Table 1 and Appendix B; sections/ppo_algorithm.tex.

## 37. References & materials

SPEAKER SCRIPT
The project builds on PPO, GAE, LIBERO, ResNet, and Stable-Baselines3. We use SB3's PPO update and implement the task interface, continuous rewards, visual projections, experiment scheduling, and analysis. The links provide the paper, code, recorded results, and videos. Codex assisted implementation and report preparation.

BACKUP DETAILS
The submitted experiment data are pinned to commit e84d1a44279f38d11151849c128e2501aa28daee. Existing native links on this page are preserved.

SOURCES
Paper references and Appendix B.
