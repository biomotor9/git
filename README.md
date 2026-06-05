# 科研项目

本仓库用于长期实验研究，强调可复现的数据分析、模型训练和人机协同迭代。

## 工作流程

1. 定义研究目标和当前假设。
2. 规划下一步实验或分析任务。
3. 将实验数据放入不由 Git 直接追踪的大数据目录。
4. 运行可复现的数据预处理、训练或分析脚本。
5. 记录结果、局限和下一步行动。

## 常用命令

```powershell
python scripts/preprocess.py --config configs/example.yaml
python scripts/train.py --config configs/example.yaml
python scripts/analyze.py --config configs/example.yaml
```

## 关键记录

- `docs/research_goal.md`：长期目标和核心假设
- `docs/research_plan.md`：分阶段研究计划
- `docs/experiment_log.md`：逐次实验记录
- `docs/literature_notes.md`：研究背景和文献笔记
