# 来源与选型依据

模型分工采用作者基于实测与评测作出的判断。工具配置和理论说明的公开来源如下。

## 公开来源

| 主题 | 链接 | 支持本方案的哪部分 |
| --- | --- | --- |
| 模型选型评测 | [AI 十项全能排行榜（作者自定义权重）](https://octathlon.wendystars.com/decathlon/leaderboard/?w=15.5,30,10,0,10,30,0,0,10,30) | 以性能优化、交互应用和系统架构为重点的权重评测；详细权重见模型路由文档 |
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

## 来自实践的设计决定

作者原话见[原始诉求](00-origin.md)。Leader-Worker 分工、具体模型分配、两轮智囊团、原话直连、Leader 代答和不可逆动作由用户确认，均来自作者的协作实践。

作者结合实测与自定义权重榜单，选择 GPT-6.2 Astra 和 GPT-6 Astra 做智囊团，Terra xhigh + Fast 做调研和思路已定的代码，Sol xhigh + Fast 做复杂或不确定的实现。完整权重、选择理由和角色档位见[模型路由](02-model-routing.md)。

## 怎样复用这些材料

先按模型路由和任务模板建立最小团队，再根据任务复杂度召集智囊团。执行中保留原话、明确任务范围，按实际用户目标验收。公开案例使用脱敏证据，工具参数参照当前版本的官方帮助。
