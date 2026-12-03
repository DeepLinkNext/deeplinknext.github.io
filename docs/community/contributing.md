---
icon: material/hand-heart-outline
---

# 贡献指南

DeepLink Next 欢迎各种形式的贡献。

## 贡献方式

### :material-code-tags: 代码贡献

1. Fork 仓库
2. 创建特性分支：`git checkout -b feat/my-feature`
3. 编写代码并添加测试
4. 修改文档后，运行 `zensical build --clean` 检查构建
5. 向原仓库提交 PR，说明改动内容和验证方法。

### :material-file-document: 文档贡献

文档与代码同等重要。所有文档源文件在 `docs/` 目录下（Markdown 格式），通过 PR 提交改进。

### :material-bug-outline: 报告问题

官网文档问题可直接[提交 Issue](https://github.com/DeepLinkNext/deeplinknext.github.io/issues/new)，附上页面地址和需要修正的内容。软件问题请从[项目目录](../subprojects/index.md)进入对应仓库，并提供以下信息。

- 项目版本或提交号、操作系统，以及与复现相关的芯片型号或网络配置
- 问题描述与复现步骤
- 期望行为 vs 实际行为
- 相关日志与性能数据

### :material-flask: 研究与论文

如果你基于 DeepLink 进行了学术研究，欢迎引用并与社区分享：

```bibtex
@software{deeplink2025,
  title = {DeepLink: Cross-Domain Heterogeneous Training System},
  institution = {Pujiang Lab},
  year = {2025},
}
```

## 本地构建文档

```bash
git clone https://github.com/DeepLinkNext/deeplinknext.github.io.git
cd deeplinknext.github.io
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-docs.txt
zensical build --clean
zensical serve
```

## 提交规范

使用 [Conventional Commits](https://www.conventionalcommits.org/)：

- `feat:` — 新功能
- `fix:` — Bug 修复
- `docs:` — 文档更新
- `perf:` — 性能优化
- `refactor:` — 重构
- `test:` — 测试

## RFC 流程

重大变更（新组件、API 变更、架构调整）需要先提交 RFC：

1. 查阅目标项目的贡献指南，按其约定提交 RFC。若未列出提案入口，可先在该项目的 Issue 中与维护者确认。
2. 社区讨论（至少 2 周）
3. Maintainers 投票
4. 通过后进入实现阶段
