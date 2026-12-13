# 模型路由与显式档位

## 先按工作性质选模型

| 角色 | 模型 | 思考强度 |
| --- | --- | --- |
| 最终决策者 | 用户 | — |
| 常驻 Leader | Claude Opus 5.5 | High |
| 首席技术顾问 | Claude Fable 5.2 | High / XHigh，按需咨询 |
| 架构师 A | GPT-6.3 Astra | High |
| 架构师 B | GPT-6 Astra | High |
| 开发工程师 | GPT-6.3 Astra | High |
| 调研工程师 | GPT-6.1 Terra | XHigh |
| 测试工程师 | GPT-6.3 Astra | Medium |

小活直接交开发自测。中等活先让调研查清原因，Leader 定方案，开发再做。大活先调研，两位架构师各出一版，Leader 比较。分歧大时请 Fable 给建议。定案后可让三位开发并行。只有大活和 Persona 部署这类高风险任务，才派测试工程师在交付前打开实际页面，点一遍关键功能。

Fable 的参与程度取决于决策难度。

1. 日常任务，Opus 独立管理。
2. 重大决策，Opus 单独咨询 Fable High。
3. 极端疑难问题，咨询 Fable XHigh。
4. 持续、多轮的高难度决策，Fable 直接接管 Leader。

没有 Claude 时，常驻 Leader 和首席技术顾问都可以选 Gemini 4 Neon（Antigravity）或 GPT-6.3 Astra（Codex）。建议两个角色用不同的模型，例如让 GPT-6.3 Astra 带队，Gemini 4 Neon 当顾问，也可以互换。Leader 用 High，顾问通常用 High，极端疑难问题用 XHigh。Gemini 4 Neon 的 High 档模型标识是 `gemini-4-neon-high`。上面四条原则照用，Leader 接替 Opus，顾问接替 Fable。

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

这组权重侧重性能优化、交互应用和系统架构。本次调整由 GPT-6.3 Astra 接替 GPT-6.2 Astra，与 GPT-6 Astra 分别设计方案。调研由 GPT-6.1 Terra 负责。开发和测试都用 GPT-6.3 Astra，思考强度分别是 High 和 Medium。

## 思考强度与速度分别记录

思考强度决定模型在推理上投入多少。默认用标准速度。只有用户坐在电脑前等结果，且没要求保持标准速度时，才开 Fast。

启动脚本分别传入模型、思考强度 `model_reasoning_effort` 和速度 `service_tier`。五份档案的速度都是 `default`。加 `-Fast` 只把这一次的速度改为 `fast`，思考强度保持原值。[Codex 配置参考](https://developers.openai.com/codex/config-reference/) · [Fast 模式](https://developers.openai.com/codex/speed/) · [配置实现](https://github.com/openai/codex/blob/main/codex-rs/config/src/config_toml.rs)

## 一份完整的启动回执

```text
角色：developer
请求模型：gpt-6.3-astra
请求深度：high
请求速度：default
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

[profiles.json](../templates/profiles.json) 收录五个 Worker 档案。调研用 `researcher`，开发用 `developer`，测试用 `tester`，两位架构师分别用 `architect-a` 和 `architect-b`。用户、Leader 和顾问在这五个档案之外。

[launch-worker.ps1](../scripts/launch-worker.ps1) 从档案读取参数。加 `-Preview` 可以先看命令。权限、范围、用户原话和验收条件写在[任务书](../templates/task.md)里。
