# 最终报告要求核对

依据 `data/course_requirements/` 内的要求原文及对应翻译。`FinalProject-20260103.md` 是既有课堂手写要求的整理稿，不冒充缺失的原始 PDF。正文没有强制页数或模板要求。

| 要求 | 本次交付 | 核对方式 |
|---|---|---|
| 问题介绍与动机 | Introduction | 说明为何研究 PPO clip 与机器人控制 |
| 环境、任务、MDP 与选择理由 | Environment and problem formulation | 区分完整 Markov 状态和实际部分观测；描述动作、奖励、终止 |
| 至少一种算法、原理与伪代码 | Model and PPO algorithm，Algorithm 1 | PPO-Clip、GAE、value loss、timeout bootstrap、训练流程 |
| 明确模型与超参数 | 模型小节、Table 1、复现附录 | 固定模型；Z/G/F/A/B/C/E/D 唯一区别为任务内 clip |
| A/B 两组配置 | A=0.1，B=0.2；C=0.3 为扩展 | 保留预设标签，不按结果重命名；开任务差异较大，关任务差异小 |
| 每组至少 5 次独立训练 | 每任务每组 5 seed，共 80 次 | 已保存 campaign 与逐 run audit；无删 seed |
| 回报随迭代变化，mean ± std | 附录 6 个 reward panels | 横轴环境步数；训练、50 初态评测和 20 留出初态测试；sample SD |
| 两种合理性检查 | 同一附录的 approximate KL / clip fraction | 每条件各两图，使用真实 optimizer update 步数，无平滑 |
| A/B 共 6 图的基础要求 | 每任务 A/B 6 panels，两个任务共 12 | C 再加 6，Z/D与E/F共再加24，G再加6，共48；两任务是额外扩展而非原要求 |
| 结果解释、局限和失败 | Results and interpretation | 不把部分进度当成功；不作统计显著性/普适最优声称 |
| 总结 | Conclusion | 回答研究问题，限定结论适用范围 |
| 已有代码/GenAI 来源和使用过程 | 复现附录、References | 明确复用 SB3 PPO，列项目自定义部分与 Codex 贡献 |
| 有结构和注释的代码 | 固定实验仓库 + 本仓库 scripts | 训练实现保留在来源 commit；报告脚本含函数说明 |
| slides 与 10 分钟展示 | `slides/slides.pdf` 与 `speaker_notes.md` | 12 页，提纲时间合计 600 秒；实际展示需组员完成 |
| 3–4 人小组、每人参与 | 不伪造名单/贡献 | 作者目前为已知的 Lewis Zhang；提交前由实际团队核实 |

## 结果与格式检查

`scripts/verify_report.py` 检查导入文件哈希、80 runs/320 evals/16000 episodes、逐 seed 汇总、曲线 mean/sample SD、数据来源、LaTeX 引用与 PDF 可读性。结果见 `evidence/verification.json`。报告与 slides 已编译，并逐页查看渲染图；检查图表、表格、公式及页面边界。自动检查不替代对真实组员名单或实际口头展示的确认。

报告使用最终固定 checkpoint，而非测试集上挑选的最佳 checkpoint。所有 50 初态评测是官方协议，训练仅用 IDs 0–29；绿色 test 只指 IDs 30–49。两任务预算不同，任务内 Z/G/F/A/B/C/E/D 预算相同，跨任务不作隔离变量的难度结论。
