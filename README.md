# Visual PPO — Final Report

The report studies **eight PPO clipping ranges across two tasks and five training seeds**. Each finding uses the relevant evidence from this 80-policy sweep: full success profiles, task comparisons and learning dynamics, seed outcomes, and policy-update diagnostics.

- [Paper PDF](main.pdf) · [LaTeX entry](main.tex)
- [Current Google Slides](https://docs.google.com/presentation/d/12PMG29gd-y77a7cBq7rskVNhFI4bm8u6NR42OR4XC6c/edit) — 25 main slides and one reference page, with a timed 10-minute script aligned with the paper. [PDF snapshot](presentation/google_slides.pdf) · [Complete English speaker notes](presentation/speaker_notes.md) · [Page map](presentation/README.md). The native presentation retains the original looping GIFs.
- [Drive project folder](https://drive.google.com/drive/folders/1FWLJxks5JNp-_I1EoK-sp6FiZPwq3sLl) · [Videos and data](https://drive.google.com/drive/folders/1bF_iKhoGwwCN7MG7H-KFtqllSLuueLEH)
- [Course requirements review](REQUIREMENTS_CHECK.md) · [Rewrite plan review](REWRITE_PLAN_REVIEW.md) · [Artifact verification](evidence/verification.json)

The old `slides/` files are archived drafts, **not the presentation deliverable**. Edit the native Google Slides rather than rebuilding or distributing those drafts.

## Findings and their direct evidence

| Finding | Most direct evidence |
|---|---|
| Performance does not improve monotonically with clipping range. | Both tasks' complete success-versus-clip profiles: [figure](figures/final_success.pdf). |
| The best observed clip differs by task setting. | Cross-task comparison of F and E: closing peaks at 0.5 (E), 97.6%; opening at 0.05 (F), 99.6%. No tested value has the highest mean on both. |
| Clip affects seed reliability as well as the mean. | [All 80 seed outcomes](figures/seed_reliability.pdf) and [counts](data/final_per_seed.csv). Opening has mixed strong/failed seeds at several intermediate values and uniformly weak seeds at Z/D; closing retains successful extreme-clip seeds. |

The overall conclusion is to assess clip using task-specific mean performance **and** seed reliability. Learning curves and update diagnostics explain differences among small, intermediate, and large clips. Task comparisons, seed trajectories, and recorded behavior provide complementary evidence. [Evidence map](evidence/conclusions.json).

## Scope and organization

Clips in increasing order: 0.01 (Z), 0.025 (G), 0.05 (F), 0.1 (A), 0.2 (B), 0.3 (C), 0.5 (E), 1.0 (D). Each of two tasks has five seeds per clip: 80 trained policies. Each run has four fixed checkpoints evaluated on 50 official initial states: 16,000 trials. Results, seeds, budgets and raw experiment records are unchanged by the narrative revision.

```text
main.tex / sections/     English report and appendix
main.pdf                Compiled report
references.tex          Primary paper and implementation references
figures/                Result plots, architecture and real rollout frames
figures/individual/     48 regenerated metric panels with shared axes
evidence/original_individual/  Immutable imported source plots
tables/                 LaTeX tables generated from saved results
data/                   Immutable results, protocols, curves and course requirements
scripts/                Import, plotting, table generation and artifact verification
evidence/               Provenance hashes and verification records
presentation/           Current native Slides PDF snapshot and speaker notes
slides/                 Superseded repository presentation drafts
EXPERIMENT_SOURCE.json  Locked experiment source commit
```

Each `config_*.pdf` figure represents one configuration, with closing left and opening right, and reward/KL/clip-fraction rows. All eight complete configuration figures appear together in the appendix, ordered by clipping range. Results and discussion opens with a short initial-state generalization check and is organized around three findings: non-monotonic performance, task-specific best observed clips, and reliability across seeds. Section 5.1 uses intermediate success and KL to interpret how clipping affects reinforcement and policy development; final comparisons use a common budget within each task. The reward/completion subsection also compares aggregate returns and timeout-related action costs. All seven figures supporting the discussion appear in the main text, including the small-clip diagnostics, individual-seed trajectories, and matched episode images. Appendix C contains all eight complete configuration figures. Two concise Limitations paragraphs cover task scope, optimization settings, sample size, PPO's interaction and estimation limits, and physical transfer. The success profile and seed matrix compare all configurations separately.

Section 3 explains the actor–critic model, GAE, PPO clipping, and update diagnostics. Algorithm 1 retains the complete 17-line training procedure. The front sections consolidate repeated explanations; Section 2 names the official task instructions and scenes, and Appendix B records exact checkpoints and curve aggregation. The cover provides the task images. All 15 numbered equations and the algorithm are preserved. The discussion follows the three-finding structure described above. The compiled report has 18 portrait pages; the discussion occupies pages 7–10, followed by references on page 11 and the appendix on page 12. Review records cover the [discussion mechanisms](evidence/discussion_mechanism_review.json), [front sections](evidence/front_compaction_review.json), and [readability](evidence/readability_revision_review.json).

## Build and verify

Overleaf uses `main.tex`; pdfLaTeX and Tectonic are supported. This revision was compiled with Tectonic. Overleaf synchronization must be triggered through Overleaf; a GitHub push alone does not establish that its editor has refreshed.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-report.txt
.venv/bin/python scripts/make_tables.py
.venv/bin/python scripts/make_figures.py
.venv/bin/python scripts/make_slide_figures.py
.venv/bin/python scripts/make_discussion_figures.py
.venv/bin/python scripts/make_overview_figures.py
mkdir -p build
tectonic --keep-logs --outdir build main.tex
cp build/main.pdf main.pdf
.venv/bin/python scripts/verify_report.py
```

Reproduction does not require retraining to compile or inspect the report. The historical experiment source is [rl_project](https://github.com/LewisZZZ-Zhang/rl_project), `report-clean-start`, locked to `e84d1a44279f38d11151849c128e2501aa28daee`. The organized code deliverable is [submission-eight-clips](https://github.com/LewisZZZ-Zhang/rl_project/tree/submission-eight-clips). `evidence/import_manifest.json` records Git blob sources and SHA256 hashes; do not replace them with live branch data. Raw checkpoints, traces and videos remain in experiment storage, with selected verified videos also on Drive.

The experiment and paper are separate sibling repositories, not third-party dependencies or submodules. Synchronize the paper remote before editing to preserve Overleaf collaborators' changes. The report acknowledges SB3, LIBERO, PyTorch/torchvision and Codex assistance. Actual team membership, participation and course submission remain separate from preparing these artifacts.

## Shared figure scales

All eight configurations share task-specific linear time axes: closing 0–250k and opening 0–800k environment steps. Return (−1 to 1.5) and clip fraction (0–100%) scales remain identical across configurations and tasks. Shorter runs stop at their observed endpoints. Approximate KL uses a separate linear Y scale for each configuration, shared by its closing and opening panels. Limits include both tasks' complete mean ± sample SD envelopes; negative lower limits represent the SD band, not negative measured KL. The Z/G diagnostic overlay uses one range covering both configurations. Source values are unchanged. Success plots share 0–100% axes and show individual seeds and means; SD remains in the tables. `scripts/figure_scales.py` is the single source for paper and slide plotting. Original imported plots remain archived under `evidence/original_individual/`; regenerated deliverable plots are under `figures/individual/`.
