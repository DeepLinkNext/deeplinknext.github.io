---
icon: material/package-variant-closed
---

# 开源子项目

## 训练、后训练与推理

<div class="grid cards" markdown>

- :material-flash:{ .lg .middle } __DLTrain · 分布式训练__

    ---

    在配有 CANN 的昇腾 Linux ARM64 环境加载 Intern-S2-Preview 35B 权重，运行示例并核对优化器是否实际更新参数。

    [代码仓库](https://github.com/DeepLinkNext/DLTrain) · [训练示例](https://github.com/DeepLinkNext/DLTrain/blob/main/examples/README.md)

- :material-chart-bell-curve:{ .lg .middle } __DLRL · 强化学习__

    ---

    复现数学与代码任务的文本强化学习实验。Hopper 实验记录列出了模型版本、评测协议和结果，仓库另提供昇腾与海光的启动说明。

    [代码仓库](https://github.com/DeepLinkNext/DLRL) · [实验记录](https://github.com/DeepLinkNext/DLRL/blob/main/docs/experiments/RUNS.md)

- :material-server-network:{ .lg .middle } __DLEnv · 后训练环境__

    ---

    通过 Bridge 接入训练框架，通过 Hub 注册环境组件。底层 UENV 负责调度任务、执行评测并记录工具调用、评分和轨迹。

    [代码仓库](https://github.com/DeepLinkNext/DLEnv) · [部署指南](https://github.com/DeepLinkNext/DLEnv/blob/main/deploy/README.md)

- :material-api:{ .lg .middle } __DLEngine · 推理服务__

    ---

    推理引擎已通过 vLLM-HUST 工作站向教师和学生开放。[进入师生工作站](https://ws.sage.org.ai/)。

    如需自行部署，可在昇腾上安装引擎并启动兼容 OpenAI API 的服务，使用仓库的聊天示例验证请求。[R11 部署与 R11.1 复核工具](../getting-started/installation.md#dlengine-r11)介绍如何固定运行版本、检查最终答案和截断，并分别查看 35B 验收与 9B 开发复测。

    [代码仓库](https://github.com/DeepLinkNext/DLEngine) · [安装与服务配置](https://github.com/DeepLinkNext/DLEngine/blob/main/engine/README.md)

</div>

## 智能体运行时

<div class="grid cards" markdown>

- :material-lan-connect:{ .lg .middle } __Pulsing · 分布式 Actor 运行时__

    ---

    用 Python 创建计数器 Actor，调用方法并读取返回值。

    [代码仓库](https://github.com/DeepLinkNext/Pulsing) · [Actor 示例](https://github.com/DeepLinkNext/Pulsing/blob/main/README.zh.md)

- :material-shield-outline:{ .lg .middle } __pVisor · Agent 容器运行时__

    ---

    暂存 Agent 对工作目录的修改，查看差异并选择要保留的文件。

    [代码仓库](https://github.com/DeepLinkNext/pVisor) · [暂存修改示例](https://github.com/DeepLinkNext/pVisor/blob/main/README.zh-CN.md)

</div>

## 生态项目与技术规划

下列条目按技术方向整理。外部项目链接指向各自的维护站点，规划条目的进展见[路线图](../overview/roadmap.md)。

### 智能体运行时

<div class="grid cards" markdown>

- :material-database-outline:{ .lg .middle } __Persisting__

    ---

    参数、轨迹和中间状态的存储与传输能力，支撑长期任务持续运行。

    [:material-github: 项目站点](https://deeplink-org.github.io/Persisting/zh/)

- :material-bug-outline:{ .lg .middle } __Probing__

    ---

    训推诊断与执行过程监控能力，让任务行为可以被追踪和分析。

    [:material-github: 项目站点](https://deeplink-org.github.io/probing/)

</div>

### 超智融合计算

<div class="grid cards" markdown>

- :material-function-variant:{ .lg .middle } __科学算子__

    ---

    将分子动力学、CFD、电磁仿真、量子化学等传统 HPC 算子表达为可被 AI 框架调度、可被超智融合芯片加速的标准化接口。

    :material-clock-outline: 规划中

- :material-folder-zip:{ .lg .middle } __科学数据压缩__

    ---

    面向 AI4S 场景的数据压缩与传输优化，提供科学数据专用压缩算法、自适应精度控制和解码端零拷贝还原。

    :material-clock-outline: 规划中

- :material-factory:{ .lg .middle } __混合精度__

    ---

    在 FP64 科学计算与 FP16/BF16 AI 计算之间自动选择精度，控制误差传播并提升超智融合芯片利用率。

    :material-clock-outline: 规划中

- :material-graph-outline:{ .lg .middle } __科学工作流__

    ---

    将仿真、分析、建模、验证等多步骤科学任务表达为可调度、可复现的计算图，支持断点续跑与参数扫描。

    :material-clock-outline: 规划中

</div>

### 下一代算力架构

<div class="grid cards" markdown>

- :material-transit-connection-variant:{ .lg .middle } __DeepLink.Across__

    ---

    跨域互联能力建设，让跨地域、跨中心算力能够以更统一的方式参与上层训推任务。

    :material-clock-outline: 规划中

- :material-graph-outline:{ .lg .middle } __DeepLink.Fabric__

    ---

    下一代算力架构底座，承接更高层次的算力架构统一与软硬协同演进。

    :material-clock-outline: 规划中

- :material-book-open-page-variant:{ .lg .middle } __SuperPod 白皮书__

    ---

    超节点技术体系白皮书 v1.0，联合 8 所高校及科研机构、16 家产业伙伴共同编著，沉淀架构分析、参考设计、SPI 评估框架与产业生态地图。

    [:material-book-open-page-variant: 阅读白皮书](https://deeplink-org.github.io/superpod-whitepaper/)

- :material-sitemap-outline:{ .lg .middle } __架构板块__

    ---

    下一代算力架构板块的项目入口，聚焦 Across、Fabric 与 SuperPod 相关方向。

    [:material-arrow-right: 查看架构板块](next-computing-architecture.md)

</div>
