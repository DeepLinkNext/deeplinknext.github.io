---
icon: material/download-outline
---

# 安装指南

按目标硬件和任务选择安装文档。

- **DLTrain** 需要已有驱动和 CANN 的 Linux ARM64 开发机。先核对[环境说明](https://github.com/DeepLinkNext/DLTrain/blob/main/tools/README.md)，再按仓库说明运行安装脚本。
- **DLRL** 按加速器选择启动流程，参见[昇腾 910B2 / 910C](https://github.com/DeepLinkNext/DLRL/blob/main/ascend/README.md) 或[海光 BW1000](https://github.com/DeepLinkNext/DLRL/blob/main/docs/platforms/BW1000.md)。
- **DLEnv** 的[部署指南](https://github.com/DeepLinkNext/DLEnv/blob/main/deploy/README.md)说明如何配置环境执行服务。
- **DLEngine** 按[安装与服务配置](https://github.com/DeepLinkNext/DLEngine/blob/main/engine/README.md)准备 CPython 3.12 和 CANN 9.1.0。安装无需模型权重或评测数据。启动服务前再核对驱动、ATB、模型权重与物理卡号。
- **Pulsing** 的 Python 安装包为 `pulsing`。环境要求与首次运行步骤见[中文指南](https://github.com/DeepLinkNext/Pulsing/blob/main/README.zh.md)。
- **pVisor** 的 Python 安装包为 `pvisor-sandbox`。环境要求与首次运行步骤见[中文指南](https://github.com/DeepLinkNext/pVisor/blob/main/README.zh-CN.md)。

## DLEngine R11

复现已有结果时，先核对 [R11 发行说明](https://github.com/DeepLinkNext/DLEngine/blob/d38f29070dcfb0d9733f60c469fd731a85ccb0e3/engine/versions/2026.11.26.11.md)中的硬件和模型。进入 DLEngine 仓库，在新的输出目录固定安装版本。

```bash
python deeplink.py install --engine-version 2026.11.26.11 --out ./dlengine-r11
```

安装后检查输出目录中的 `engine-selection.json`。标准配置为双卡 Qwen3.5-35B-A3B BF16 TP2。9B 和 Intern-S2 需要各自核验过的运行时。

### R11.1 离线复核工具

[下载 DLEngine R11.1 工具包及 SHA-256 校验文件](https://github.com/DeepLinkNext/DLEngine/releases/tag/dlengine-tools-v20261227-r11-1)。工具包只读取本地记录，无需安装引擎或连接设备。R11.1 是工具版本，安装推理服务仍使用上面的 `2026.11.26.11`。

在下载目录执行 `sha256sum -c DLEngine-R11.1-tools.zip.sha256`，核对压缩包的文件名和摘要。校验通过后解压到新目录，进入 `R11.1` 后使用 Python 3.11 或 3.12 运行下列命令。第二条命令需要先把 [9B 公开复测文件](https://vllm-hust.sage.org.ai/data/r11-c24-screen-v1.json) 按原文件名保存在当前目录。

```bash
python -IB tools/r11_1.py self-test
python -IB tools/r11_1.py c24 r11-c24-screen-v1.json
```

#### 离线复核最终答案

完成 MMLU-Pro 的 200 题长回答实验后，可在本地核对最终答案。将 `RUN` 指向这次单组实验输出目录，`MMLU_INPUTS` 指向冻结数据包的 `mmlu/inputs` 目录。

```bash
python -IB tools/r11_1.py mmlu "$RUN" "$MMLU_INPUTS"
```

[复核指南](https://github.com/DeepLinkNext/DLEngine/blob/d38f29070dcfb0d9733f60c469fd731a85ccb0e3/tools/R11.1.md)说明如何区分推理中途的选项、最终选项、截断和未解析。该工具只读取记录，保留原评分与模型服务配置。

### 如何读实测结果

R11.1 沿用 R11 的推理数据。R12 将验证多实例部署下 RIDE 分流与 Controller 限流的联动收益，尚未发布。单实例复测不计入 R12 验收。

- [35B 正式验收](https://github.com/vLLM-HUST/llm-workloads-and-benchmarks/blob/c78d19ee59ee907d737c40674d58b3977c72997d/reports/r11-35b-steady-mixed-1536-full-20261126/README.md)对应双卡默认配置，结论仅适用于报告中的模型和工况。
- [R11 请求限流对照](https://vllm-hust.sage.org.ai/controlplane/?release=r11#results)逐项比较直连和 Controller 限流。查看吞吐时请同时核对每项请求总数、达到输出上限的次数和质量结果。[固定版本报告](https://github.com/vLLM-HUST/llm-workloads-and-benchmarks/blob/08a41eb21c22ec356f96f63e14275c9725921663/reports/controller-r11-20261227/README.md)保留了五项测试的配置和结果。
- [9B 单实例开发复测](https://github.com/vLLM-HUST/llm-workloads-and-benchmarks/blob/7b5f8359ce10b1584b60cac53b61d9bce9314ddd/reports/r11-isolated-1226/joint.md)比较原版、RIDE 流式额度调整、GDN 窄图分块和联动。三轮联动都增加了截断，未启用该策略。双副本限流层的联动收益仍待验证。
