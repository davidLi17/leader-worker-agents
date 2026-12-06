# 模型路由与显式档位

## 先按工作性质选模型

这套模型分工是作者结合实测与评测作出的判断。复杂方案交给擅长深度分析的模型，调研和思路已定的代码交给速度快、成本低的模型，Leader 负责按这套分工派活。

| 任务类型 | 指定模型 | 深度 | 速度 | 工作职责与升级条件 |
| --- | --- | --- | --- | --- |
| 调研、定位、证据核实 | GPT-6.1 Terra | xhigh | Fast | 整理事实与证据；需要写入时交实现任务 |
| 复杂或存在不确定性的代码 | GPT-6.1 Sol | xhigh | Fast | 按任务授权写入和验证 |
| 简单、实现路线明确的代码 | GPT-6.1 Terra | xhigh | Fast | 出现架构疑问、隐藏状态或持续失败时升级给 Sol |
| 智囊团 A | GPT-6 Astra | high | default，显式指定 | 只审不干活：只出审查意见，执行回到 Worker |
| 智囊团 B | GPT-6.2 Astra | high | default，显式指定 | 只审不干活；与 A 使用同一事实包，执行回到 Worker |

Leader 可使用 Antigravity 的 Gemini 4 Neon 或 Claude Code 的 Claude Opus 5.5。Leader 的深度和速度沿用用户当前明确设置并写入任务回执，避免派发时意外改变。Antigravity 官方资料中可以核对模型选择方式；本方案的角色划分由实践决定。[Antigravity 模型文档](https://antigravity.google/docs/models/)

## 选型依据：实测与自定义权重评测

作者参考 [AI 十项全能排行榜](https://octathlon.wendystars.com/decathlon/leaderboard/?w=15.5,30,10,0,10,30,0,0,10,30)，按研发中各项能力的重要程度设置以下权重：

| 能力项 | 作者自定义权重 |
| --- | --- |
| 数学推理 | 15.5 |
| 性能优化 | 30 |
| 算法对抗 | 10 |
| 空间推理 | 0 |
| 几何建模 | 10 |
| 交互应用 | 30 |
| 游戏开发 | 0 |
| 物理模拟 | 0 |
| 视觉渲染 | 10 |
| 系统架构 | 30 |

这组权重侧重性能优化、交互应用和系统架构。在该权重下，GPT-6.2 Astra 排名第一，GPT-6 Astra 也在前列，作者据此选择它们组成智囊团，负责方案推演、边界分析与交叉审查。

Terra 在这个榜单里的分数不高，但作者实测认为它快且便宜，因此用 Terra xhigh + Fast 做调研取证和思路已定的代码。复杂或拿不准的代码则交给 Sol xhigh + Fast。这套选择同时考虑任务能力、执行速度和成本。

## 深度与速度分别记录

深度控制模型投入多少推理预算；Fast 是服务速度档位，通常涉及资源与费用。模型、深度、速度组成三个独立字段。模板中任何一项都不能省略；需要沿用设置时，先读取并填入具体值。

Codex 配置支持 `model_reasoning_effort` 与 `service_tier`。示例使用 `service_tier = "fast"`；当前官方源码也处理该历史名称。启动脚本从角色档案读取这两项参数，并随任务记录运行回执。[Codex 配置参考](https://developers.openai.com/codex/config-reference/) · [Fast 模式](https://developers.openai.com/codex/speed/) · [配置实现](https://github.com/openai/codex/blob/main/codex-rs/config/src/config_toml.rs)

## 一份完整的启动回执

```text
角色：complex-code
请求模型：gpt-6.1-sol
请求深度：xhigh
请求速度：fast
实际模型：由运行端填写
实际深度：已核实值；无法读取时写未核实
实际服务档位：响应记录中的值；没有回执时写未知
客户端版本：由运行端填写
工作目录：内部任务记录中的相对标识
首条任务：已送达 / 未送达
原话核对：与本次原文一致 / 缺失
```

请求参数、客户端显示、服务端实际返回分开记录，便于复查启动配置与执行结果。

## 复用配置

[profiles.json](../templates/profiles.json) 是本仓库启动脚本使用的角色档案，格式属于本仓库。它不包含账号、令牌或真实机器路径。每个任务还需填写权限、范围、用户原话和验收条件。

[launch-worker.ps1](../scripts/launch-worker.ps1) 把档案转成显式 Codex 参数，Preview 用于查看生成的启动命令。智囊团按职责分工只审不干活：只出审查意见，执行回到 Worker；启动方式与权限沿用运行环境。
