---
icon: material/play-outline
---

# 快速开始

## 师生在线试用

[进入 DLEngine 师生工作站](https://ws.sage.org.ai/)，使用工作站提供的推理服务。自行部署时可先查看 [R11 部署与 R11.1 复核工具](installation.md#dlengine-r11)。

## 在自己的环境运行

按手头的环境选择示例。运行前可在[安装指南](installation.md)核对依赖和硬件要求。

| 项目与环境 | 运行示例 | 预期结果与反馈 |
| --- | --- | --- |
| **Pulsing** · Python | [创建计数器 Actor 并调用方法](https://github.com/DeepLinkNext/Pulsing/blob/main/README.zh.md) | 读到更新后的计数值。[反馈 Pulsing 问题](https://github.com/DeepLinkNext/Pulsing/issues) |
| **pVisor** · Python，需满足运行时的平台要求 | [暂存工作目录的修改](https://github.com/DeepLinkNext/pVisor/blob/main/README.zh-CN.md) | 可查看文件差异，选择要保留的修改。[反馈 pVisor 问题](https://github.com/DeepLinkNext/pVisor/issues) |
| **DLTrain** · 昇腾 Linux ARM64、CANN、Intern-S2-Preview 35B 权重 | [启动示例训练](https://github.com/DeepLinkNext/DLTrain/blob/main/examples/README.md) | 在运行目录核对逐步指标和参数更新记录。[反馈 DLTrain 问题](https://github.com/DeepLinkNext/DLTrain/issues) |
| **DLRL** · 按加速器与模型选择实验 | [复现数学或代码任务](https://github.com/DeepLinkNext/DLRL/blob/main/docs/experiments/RUNS.md) | 可与相同评测协议的运行记录对照。[反馈 DLRL 问题](https://github.com/DeepLinkNext/DLRL/issues) |
| **DLEnv** · 已配置环境执行服务 | [配置任务并运行](https://github.com/DeepLinkNext/DLEnv#快速开始) | 可查看回答、工具调用和评分。[反馈 DLEnv 问题](https://github.com/DeepLinkNext/DLEnv/issues) |
| **DLEngine** · 昇腾、匹配的 CANN 与模型权重 | [启动推理服务并运行聊天示例](https://github.com/DeepLinkNext/DLEngine/blob/main/engine/README.md) | 接口返回模型回答。[反馈 DLEngine 问题](https://github.com/DeepLinkNext/DLEngine/issues) |

反馈时请附上项目版本、运行环境、实际输出和预期结果。若问题来自本站说明，可[反馈文档问题](https://github.com/DeepLinkNext/deeplinknext.github.io/issues/new)。
