---
hide:
  - navigation
  - toc
---

<section class="landing-hero" markdown>
<div class="landing-hero__content" markdown>

# AI4S 的开放算力基座

<div class="landing-hero__lede" markdown>

DeepLink Next 面向 AI for Science 开发异构算力软件。你可以从这里验证一次模型参数更新、复现强化学习实验、采集环境轨迹，或部署推理服务。

</div>

<div class="landing-hero__actions" markdown>

[从项目开始](getting-started/index.md){ .md-button .md-button--primary }
[探索架构设计](architecture/index.md){ .md-button }

</div>

</div>
</section>

## 开源项目

<div class="landing-projects" markdown>

- :material-flash: **[DLTrain](https://github.com/DeepLinkNext/DLTrain)**

    分布式训练

    [训练示例](https://github.com/DeepLinkNext/DLTrain/blob/main/examples/README.md)

- :material-chart-bell-curve: **[DLRL](https://github.com/DeepLinkNext/DLRL)**

    强化学习

    [实验记录](https://github.com/DeepLinkNext/DLRL/blob/main/docs/experiments/RUNS.md)

- :material-server-network: **[DLEnv](https://github.com/DeepLinkNext/DLEnv)**

    后训练环境

    [部署指南](https://github.com/DeepLinkNext/DLEnv/blob/main/deploy/README.md)

- :material-api: **[DLEngine](https://github.com/DeepLinkNext/DLEngine)**

    推理服务 · [R11 部署与 R11.1 复核工具](getting-started/installation.md#dlengine-r11)

    [进入师生工作站](https://ws.sage.org.ai/) · [安装与服务配置](https://github.com/DeepLinkNext/DLEngine/blob/main/engine/README.md)

- :material-lan-connect: **[Pulsing](https://github.com/DeepLinkNext/Pulsing)**

    分布式 Actor 运行时

    [Actor 示例](https://github.com/DeepLinkNext/Pulsing/blob/main/README.zh.md)

- :material-shield-outline: **[pVisor](https://github.com/DeepLinkNext/pVisor)**

    Agent 容器运行时

    [暂存修改示例](https://github.com/DeepLinkNext/pVisor/blob/main/README.zh-CN.md)

</div>

## 架构与演进方向

![DeepLink Next 整体架构示意图](assets/deeplink_architecture-transparent.svg)

---

## 两条主线

<div class="evolution-grid" markdown>
<div class="evolution-card phase-1" markdown>
### :material-code-braces: 软件线 — 驾驭算力

**芯片协同 → 规模训练 → 智能运行**

从统一算子抽象让国产芯片共同工作，到持续学习与池化执行体系支撑超大规模训推，再到智能体运行时让 AI 长期自主运行。每一步都在回答：算力如何被有效使用。
</div>

<div class="evolution-card phase-2" markdown>
### :material-memory: 硬件线 — 造出算力

**纯软件跨域 → DeepLink.Across → DeepLink.Fabric**

从让跨域异构算力先可用，到 DeepLink.Across 承接跨域互联，再到 DeepLink.Fabric 支撑下一代算力架构。每一步都在回答：算力从何而来。
</div>
</div>

---

## 继续探索

<div class="grid cards" markdown>

- :material-map-outline:{ .lg .middle } __查看路线图__

    季度级里程碑、交付物清单、2026–2028 时间线。

    [:material-arrow-right: 了解我们什么时候交付什么](overview/roadmap.md)

- :material-sitemap-outline:{ .lg .middle } __深入技术架构__

    四层施工图、核心组件详解、软硬协同演进路径。

    [:material-arrow-right: 了解我们怎么设计](architecture/index.md)

- :material-handshake-outline:{ .lg .middle } __参与生态__

    提交代码、改进文档，或代表高校和企业参与联合研究。

    [开发者贡献指南](community/contributing.md) · [机构合作方式](about/index.md)

</div>
