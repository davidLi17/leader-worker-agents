# 来源、配置依据与待核实事项

核验日期：2026-12-06。外部工具持续更新，使用时以本机版本帮助和当前官方资料为准。

## 公开来源

| 主题 | 链接 | 支持本方案的哪部分 |
| --- | --- | --- |
| Herdr Core 定位与平台说明 | [上游仓库](https://github.com/herdrdev/herdr-core) | hc 的持久终端、父子关系、状态来源、Windows shell 说明 |
| Herdr 模板 | [templates.md](https://github.com/herdrdev/herdr-core/blob/master/docs/templates.md) | 模板目录、行式 header、启动命令、sh 依赖、首条任务 |
| Herdr 命令 | [commands.md](https://github.com/herdrdev/herdr-core/blob/master/docs/commands.md) | run、send、read、wait 等命令入口 |
| Herdr 产品入口 | [官方网站](https://herdr.dev/) | App 与 Core 的产品入口 |
| Antigravity 模型选择 | [官方模型文档](https://antigravity.google/docs/models/) | Gemini 4 Neon 名称及选择方式 |
| Claude Code 更新 | [Advanced setup](https://code.claude.com/docs/en/setup#disable-auto-updates) | DISABLE_AUTOUPDATER 与 doctor 检查 |
| Claude Code 工作区信任 | [Permissions](https://code.claude.com/docs/en/permissions#project-allow-rules-and-workspace-trust) | 目录信任、后台启动与规则生效条件 |
| Claude Code 设置 | [Settings](https://code.claude.com/docs/en/settings) | 个人配置与项目配置的作用域 |
| Codex 配置 | [Configuration reference](https://developers.openai.com/codex/config-reference/) | 模型、推理深度、服务档位和信任配置 |
| Codex 速度 | [Fast modes](https://developers.openai.com/codex/speed/) | 速度档位与配置入口 |
| Codex 配置实现 | [config_toml.rs](https://github.com/openai/codex/blob/main/codex-rs/config/src/config_toml.rs) | service_tier 字段及历史 fast 名称处理 |
| 残差学习 | [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) | 残差映射与恒等捷径的理论来源 |
| 数据处理不等式 | [KTH Information Theory，PDF 第 12 页](https://people.kth.se/~skoglund/edu/infotheory/slides/lec1.pdf) | 马尔可夫链条件下互信息的不等式 |
| GitHub 发布 | [gh repo create](https://cli.github.com/manual/gh_repo_create) | 从本地仓库创建 public 远程仓库与 push 参数 |

## 来自实践的设计决定

用户原话见[原始诉求](00-origin.md)。Leader-Worker 分工、具体模型分配、两轮智囊团、原话直连、Leader 代答和不可逆动作由用户确认，均来自本任务给定实践。公开资料支持所引用的工具机制；模型搭配的效果需要在实际任务中评估。

## 未核实与未覆盖

- 没有使用读者账号逐一启动全部模型；账号可用性、额度和实际服务档位需运行时核验。
- 没有在本轮改变任何客户端的自动更新、信任或权限配置；示例供读者在授权范围使用。
- GitHub 远程发布未执行，公开地址和远程渲染尚不存在。
- “原话直连”是协作机制与设计类比，收益尚未通过对照实验量化。
- 私有故障经历只提炼成匿名经验；公开仓库没有附私有日志或会话链接。

## 建议怎样评估这套实践

用相近任务记录验收通过率、遗漏硬约束次数、返工次数、用户被追问次数、耗时和费用。比较“只有摘要”与“原话加解释”的交接方式，控制任务难度和模型配置，再判断额外材料的收益。数据在取得授权并脱敏后才进入公开案例。
