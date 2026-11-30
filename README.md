# RL Project — Final Report

本仓库用于课程最终论文与展示材料。保留 Overleaf 导入的 `main.tex` 作为论文入口，正文尚待撰写。

## 文件安排

```text
main.tex                 论文入口（保留现有 Overleaf 文件）
figures/                 论文采用的图，优先 PDF，另可放 PNG
tables/                  论文采用的表格与 CSV
slides/                  展示材料
EXPERIMENT_SOURCE.json   实验来源、固定提交与结果文件路径
```

目前 figures、tables、slides 仅建立目录；尚未复制实验产物或改写论文。训练代码、环境、模型权重和 rollout 视频保留在实验仓库/145，不放进论文仓库。

## 实验来源

- 实验仓库：[LewisZZZ-Zhang/rl_project](https://github.com/LewisZZZ-Zhang/rl_project)，分支 `report-clean-start`。
- 本轮正式结果固定提交：`4cb518ffd68c16169690354be506b4ebf498b76d`。
- [结果与讨论](https://github.com/LewisZZZ-Zhang/rl_project/tree/4cb518ffd68c16169690354be506b4ebf498b76d/doc/final_report/ANALYSIS.md)、[逐 seed 矩阵](https://github.com/LewisZZZ-Zhang/rl_project/tree/4cb518ffd68c16169690354be506b4ebf498b76d/doc/final_report/RESULTS.md)、[18 张图及数据](https://github.com/LewisZZZ-Zhang/rl_project/tree/4cb518ffd68c16169690354be506b4ebf498b76d/doc/final_report/evidence/figures)。
- [课程要求原文与翻译清单](https://github.com/LewisZZZ-Zhang/rl_project/tree/4cb518ffd68c16169690354be506b4ebf498b76d/doc/course_requirements/manifest.json)。
- 30 次训练：2 任务 × 3 个 clip × 5 seed；120 次 checkpoint 评测，6,000 回合。范围和局限以实验记录为准。

后续导入图表时，以 `EXPERIMENT_SOURCE.json` 中固定提交为依据，记录导入来源；不要直接追随实验分支的最新 HEAD 覆盖论文图表。当前文件只登记来源，没有声称已经导入图表。

## 两个仓库如何协作

本机放置为并列独立仓库：

```text
/home/lewis/projects/RL/
├── ppo-report-clean/     实验代码与证据（report-clean-start）
└── RL-Project-Paper/     论文（main）
```

论文和代码分别 commit/push；论文不作为实验仓库的 submodule，也不放在 `third_party/`。这样论文可以独立协作，不需要每次修改论文后再更新代码仓库的 gitlink。实验版本通过固定 commit 明确记录。

通常在编辑前先 `git pull --ff-only`，提交后 `git push origin main`。如同时通过 Overleaf 编辑，先同步远端并检查差异；本仓库不自动配置 Overleaf 与 GitHub 的同步，也不覆盖他人的修改。

如未来需要一个顶层仓库同时锁定代码和论文的完整版本，可以在单独的交付仓库里把两者都作为 submodule；当前不需要这一层。
