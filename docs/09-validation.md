# 本次交付验证

核验日期：2026-12-06。以下检查针对本次本地交付，完整回执和原始检查文件另存于仓库外的交付报告及证据包。

| 检查 | 结果 | 证据与范围 |
| --- | --- | --- |
| 内容与相对链接 | 通过 | 26 个文件、16 个 Markdown、44 个本地链接；check_repo.py |
| AI 配图 | 通过 | 4 张 PNG，均为 1672 × 941，已嵌入 README；逐图查看 |
| 图片隐私 | 已移除并通过 | 公开副本去除溯源元数据，像素摘要逐图保持一致；PNG CRC 检查 |
| 用户原话 | 通过 | docs/00-origin.md 原文与输入逐字比较一致 |
| Mermaid | 通过 | 4 个代码块通过 Mermaid 12.4.1 解析并在独立无头 Chrome 中生成 SVG |
| PowerShell | 通过 | PS7 语法解析，5 个模型档案均完成 Preview 检查 |
| 扫描器检测样例 | 通过 | 仓库外 10 项样例覆盖隐私类别与 PNG CRC 损坏 |
| 文件隐私 | 通过 | 正文、文件名、图片元数据；外部私有词表 6 项；未检出问题 |
| 本地提交与历史 | 交付报告记录 | 匿名署名、空邮箱；提交后再次运行 --history，记录对象数量及结果 |
| GitHub 发布 | 未执行 | 本轮只准备本地仓库，未创建远程仓库或推送 |

## 复查命令

```powershell
python ./scripts/check_repo.py --history
pwsh -NoProfile -File ./scripts/launch-worker.ps1 -Profile complex-code -Preview
git diff --check
git status --short
git remote -v
```

私有词表仅在内部检查时通过 `--deny-file` 传入，保存在仓库外。公开检查脚本检查文本、文件名、PNG 容器与可达 Git 历史；图片中的文字和视觉内容由人工逐图核验。

## 环境与未覆盖范围

本地环境：Windows、PowerShell 7.7.0、Git 2.55.0、Python 3.12.10、Node 24.22.0、hc 0.1.22、Codex CLI 0.173.0。Mermaid 及其验证依赖安装在临时目录，未加入仓库或读者项目依赖。

首次在纯 Node 环境解析 Mermaid 时遇到 DOM 净化依赖，补装 DOM 库又遇到依赖下载超时；最终改用真实无头 Chrome 完成全部解析与 SVG 渲染。浏览器使用本任务独立的临时配置目录，未操作现有浏览器窗口。

未执行全部模型的真实启动与端到端协作，账号可用性、实际服务档位和真实任务收益待运行核验。没有修改 CLI 全局设置，没有部署服务；远程 GitHub 的 README 与 Mermaid 渲染尚未核验。外部资料已查阅，未对全部链接运行持续可用性检查。踩坑经验含匿名历史取证的归纳，本轮未复现旧故障。
