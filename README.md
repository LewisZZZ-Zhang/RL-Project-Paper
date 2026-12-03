# Visual PPO — Final Report

最终报告研究：在固定模型、奖励和任务内训练预算下，PPO clip range 如何影响学习过程、最终成功率和 seed 稳定性。

- **[论文 PDF](main.pdf)** · [LaTeX 入口](main.tex)
- **[展示 PDF](slides/slides.pdf)** · [10 分钟讲稿提纲](slides/speaker_notes.md)
- **[首页概览图](figures/teaser.pdf)** · **[Actor–Critic 架构图](figures/actor_critic_architecture.pdf)**（另有 SVG 和 PNG）
- [课程要求逐项核对](REQUIREMENTS_CHECK.md)
- [来源与验证记录](evidence/verification.json)

正式结果：两任务分别训练，Z/G/F/A/B/C/E/D 的 clip 为 0.01/0.025/0.05/0.1/0.2/0.3/0.5/1.0，各 5 个 seed，共 80 次训练。每次训练在 4 个固定 checkpoint 各评测 50 个官方初态。关抽屉为66.4%、80.4%、89.2%、94.0%、95.6%、94.0%、97.6%、75.2%；开抽屉为3.2%、77.6%、99.6%、91.6%、70.8%、70.8%、71.6%、0.4%。Z/D按教师建议在ABC之后追加；E/F按用户要求在五组之后追加；G=0.025在七组之后追加。论文同时给出 sample SD、全部 seed、失败分析、训练/测试回报与 PPO sanity checks，不声称统计显著性或通用最优值。

## 文件与来源

```text
main.tex / sections/     英文论文正文与附录
main.pdf                已编译论文
references.tex          一手文献与实现引用
figures/                论文图、实际 rollout 截帧；individual/ 为48 张图
tables/                 从已保存数据生成的 LaTeX 表格
data/                   固定版本的结果、曲线、协议、审计和要求原文/翻译
scripts/                导入、画图、生成表格与验证脚本
slides/                 展示源码、PDF 与讲稿提纲
evidence/               来源 SHA256 清单、截帧记录、验证结果
EXPERIMENT_SOURCE.json  实验仓库与固定 commit
```

实验来源：[LewisZZZ-Zhang/rl_project](https://github.com/LewisZZZ-Zhang/rl_project)，`report-clean-start`，固定提交 `e84d1a44279f38d11151849c128e2501aa28daee`。`evidence/import_manifest.json` 逐文件记录 Git 来源和 SHA256。原始模型、视频和 traces 保留在实验仓库/145 存储中，不上传论文 Git。新增的绿色测试曲线是原来 50 次评测中 IDs 30–49 的子集，不是新实验。

## 构建

Overleaf 入口为 `main.tex`，可使用 pdfLaTeX；本次交付使用 Tectonic 0.17.0 编译并检查 PDF。源文件和图表均在仓库中，不需要训练环境即可编译。

```bash
mkdir -p build
tectonic --keep-logs --outdir build main.tex
tectonic --keep-logs --outdir build slides/slides.tex
cp build/main.pdf main.pdf
cp build/slides.pdf slides/slides.pdf
```

若使用 TeX Live，可在仓库根目录运行 `latexmk -pdf main.tex`；展示可在 `slides/` 中运行 `latexmk -pdf slides.tex`。需要正常安装所引用的 LaTeX 包。Overleaf/GitHub 的自动同步没有由本仓库配置。

重新生成图表与核对：

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-report.txt
.venv/bin/python scripts/make_tables.py
.venv/bin/python scripts/make_figures.py
.venv/bin/python scripts/make_overview_figures.py
# 重新编译并复制两个 PDF 后：
.venv/bin/python scripts/verify_report.py
```

如需重新导入证据，先执行 `python3 scripts/import_results.py --experiment-repo ../ppo-report-clean`。该脚本使用固定 commit 的 Git blobs，不读取移动中的分支最新结果。重新导入和生成图表不会启动训练。

## 仓库组织

本机两个独立仓库并列：`/home/lewis/projects/RL/ppo-report-clean` 保存实验，`/home/lewis/projects/RL/RL-Project-Paper` 保存论文。无需 submodule，也不把论文放在 `third_party/`；论文通过 commit 锁定实验来源。分别 commit/push，编辑前同步远端，避免覆盖 Overleaf 合作者的修改。

作者栏按已知信息填写 Lewis Zhang。课程另有 3–4 人分组、全员参加实际展示的要求；团队名单和分工应由组员按真实情况补齐，生成 PDF 并不代表已经完成口头展示。现有 12 页 slides 和总计 10 分钟的讲稿提纲可用于准备。

Codex 参与代码、验证、图表和正文制作；具体外部代码与生成式 AI 使用在论文附录中披露。

Figure organization: `figures/config_{z,g,f,a,b,c,e,d}.pdf` (and PNG) contains one configuration per figure, ordered by clip. Left/right columns are closing/opening; rows are reward, approximate KL and clipping fraction. `final_success.pdf` is the separate cross-configuration summary.

Presentation labels put the parameter first, for example `clip = 0.05 (F)`. Figures and tables follow increasing clip order; historical configuration letters and artifact filenames remain unchanged.
