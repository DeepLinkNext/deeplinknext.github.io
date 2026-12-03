# DeepLink Next 官网

本仓库维护 [DeepLink Next 官网](https://deeplinknext.github.io/) 的文档、导航与页面样式。组织公开的工程项目包括 [DLTrain](https://github.com/DeepLinkNext/DLTrain)（分布式训练）、[DLRL](https://github.com/DeepLinkNext/DLRL)（强化学习）、[DLEnv](https://github.com/DeepLinkNext/DLEnv)（后训练环境）、[DLEngine](https://github.com/DeepLinkNext/DLEngine)（推理服务）、[Pulsing](https://github.com/DeepLinkNext/Pulsing)（分布式 Actor 运行时）、[pVisor](https://github.com/DeepLinkNext/pVisor)（Agent 容器运行时）。

## 本地预览

在仓库根目录执行以下命令。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-docs.txt
zensical serve
```

页面源文件位于 `docs/`，导航与站点配置位于 `mkdocs.yml`。提交前运行 `zensical build --clean`。主分支上的文档变更通过 GitHub Actions 构建并部署到 GitHub Pages。
