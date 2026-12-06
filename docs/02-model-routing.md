# 模型路由与显式档位

## 先按工作性质选模型

本表记录用户已有实践。型号名称和偏好来源于任务说明；账号是否能用到同名模型、当前服务是否接受所选深度和速度，需要在运行环境核实。

| 任务类型 | 指定模型 | 深度 | 速度 | 默认权限与升级条件 |
| --- | --- | --- | --- | --- |
| 调研、定位、证据核实 | GPT-6.1 Terra | xhigh | default，显式指定 | 只读；发现需要写入时交实现任务 |
| 复杂或存在不确定性的代码 | GPT-6.1 Sol | xhigh | Fast | 按任务授权写入和验证 |
| 简单、实现路线明确的代码 | GPT-6.1 Terra | xhigh | Fast | 出现架构疑问、隐藏状态或持续失败时升级给 Sol |
| 智囊团 A | GPT-6 Astra | high | default，显式指定 | 只读；需要补证交 Worker |
| 智囊团 B | GPT-6.2 Astra | high | default，显式指定 | 只读；与 A 同一事实包 |

Leader 可使用 Antigravity 的 Gemini 4 Neon 或 Claude Code 的 Claude Opus 5.5。Leader 的深度和速度沿用用户当前明确设置并写入任务回执，避免派发时意外改变。Antigravity 官方资料中可以核对模型选择方式；本方案的角色划分由实践决定。[Antigravity 模型文档](https://antigravity.google/docs/models/)

## 深度与速度分别记录

深度控制模型投入多少推理预算；Fast 是服务速度档位，通常涉及资源与费用。模型、深度、速度组成三个独立字段。模板中任何一项都不能省略；需要沿用设置时，先读取并填入具体值。

Codex 配置支持 `model_reasoning_effort` 与 `service_tier`。示例使用 `service_tier = "fast"`；当前官方源码也处理该历史名称。实际接受与返回的档位必须通过当前客户端或服务回执核对。[Codex 配置参考](https://developers.openai.com/codex/config-reference/) · [Fast 模式](https://developers.openai.com/codex/speed/) · [配置实现](https://github.com/openai/codex/blob/main/codex-rs/config/src/config_toml.rs)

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

请求参数、客户端显示、服务端实际返回分开记录。缺少实际服务档位时可继续其他已授权工作，但回执应写明“档位未知”；型号缺失或被替换则由 Leader 决定是否继续。

## 复用配置

[profiles.json](../templates/profiles.json) 是本仓库启动脚本使用的角色档案，格式属于本仓库。它不包含账号、令牌或真实机器路径。每个任务还需填写权限、范围、用户原话和验收条件。

[launch-worker.ps1](../scripts/launch-worker.ps1) 把档案转成显式 Codex 参数。预览只核对命令构成；真实启动后的模型可用性、登录和档位另行验收。Agent 的读写权限通过已经授权的运行环境配置，角色提示词也要明确“只读”或允许写入的范围。
