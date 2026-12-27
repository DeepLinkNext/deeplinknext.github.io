# 网站检查与外链巡检

## 提交与部署

文档站在 PR 与主分支构建时，在生成的公开站点上验证全部页面，包括子目录和跳转入口。390 像素使用深色，1440 像素使用浅色。检查标题、语言、脚本异常、本站请求、整页横向溢出、资源和片段导航。外站脚本、字体和图片不参与离线渲染，外链另行检查。页面不能靠删除入口来通过检查。计划下线时同步更新 `scripts/site_rules.py` 的发布范围、引用和对应测试。

按 docs 中的 Markdown 与 Zensical 输出核对入口，检查 DLEngine 安装、校验说明和 DLRL 迁移链接。 `scripts/check_site_freshness.py` 防止已确认的旧地址和不正确的版本声明回流。正式升级推理版本或替换制品时，先复核发行记录，再同步更新该脚本、`scripts/check_downloads.py` 和测试中的版本边界。

图片放大组件使用本站的 `docs/assets/vendor/glightbox-3.3.1/`。JS、CSS 和 MIT 许可来自 [glightbox 3.3.1](https://registry.npmjs.org/glightbox/-/glightbox-3.3.1.tgz)。升级时核对 npm 的 SHA-512 完整性记录和许可，再更新本地文件、模板与摘要测试。浏览器会在屏蔽站外依赖的情况下实际打开和关闭图库。

## 线上巡检

[Public site health](https://github.com/DeepLinkNext/deeplinknext.github.io/actions/workflows/public-site-health.yml) 每日北京时间 05:47 运行，也可以在 Actions 选择默认分支后点击 Run workflow。巡检只读，不能部署。检查线上页面、发布附件的 SHA-256 和从实际页面提取的外链。按固定 Git 提交合并核对文件树，对下载站只取必要的文件头。重定向逐跳校验。重要下载文件按固定清单核对完整摘要。对本轮已校验的下载，按完整地址（含版本参数）和预置 SHA-256 匹配并复用结果。失败项不会因重复探测而转为成功。

- 打开 Actions 运行摘要，下载 `production-site-health` 查看 `pages.json`、`external.json` 和 `downloads.json`。构建阶段的 `build-site-health` 保存本次页面结果和链接清单。线上报告保留 30 天，构建报告保留 14 天。
- `broken` 包括复查后仍为 404 或 410 的公开入口、HTTPS 降级、固定提交缺文件和下载返回 HTML。发现确定错误或全部无法核实时，任务失败。按 `sources` 定位页面，修正原始引用，提交后再跑一次巡检。
- `blocked`、`restricted`、`retry` 分别表示外站拦截、需要权限和待复查。它们单列告警，不计为已验证。若问题持续，核实权限和来源再决定是否迁移。CI 不会自动删除链接或改变历史报告。

对已知登录入口，验证登录页和目标一致。GitHub 工单入口必须返回原表单地址，其他链接意外跳转到登录页仍会告警。巡检不登录用户账号，也不提交工单。

## 在本地复核

使用 Python 3.12 和 Chromium。在仓库根目录运行以下命令。将 `PUBLIC` 换成已生成的站点目录，`--live` 用于复查正式域名。产物放在发布目录外。

```bash
python -m pip install playwright
python -m playwright install chromium
python scripts/check_site_freshness.py
python scripts/check_site.py --root PUBLIC --output ../audit-build
python scripts/check_site.py --live --output ../audit-live
python scripts/check_downloads.py --output ../audit-live/downloads.json
python scripts/check_external_links.py --input ../audit-live/links.json --downloads ../audit-live/downloads.json --output ../audit-live/external.json
```
