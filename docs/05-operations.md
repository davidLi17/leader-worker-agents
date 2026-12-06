# 实操配置与启动核验

## 一、先核对正在使用的工具

```powershell
pwsh --version
hc --version
hc run --help
hc templates
codex --version
codex --help
claude --version
agy --help
```

这些是读者环境的检查命令。本仓库交付时核对了本机 PS7、Git、Codex 与 hc 帮助；没有替读者启动 Worker 或修改任何 CLI 全局配置。版本范围见[验证记录](09-validation.md)。

Herdr Core 使用 `hc`。旧版 `herdr` 的 pane 命令不能直接混用。Core 模板目录、shell 配置及任务送达语义以[上游 README](https://github.com/herdrdev/herdr-core)、[模板文档](https://github.com/herdrdev/herdr-core/blob/master/docs/templates.md)和本机帮助为准。

## 二、关闭子 Agent 自动更新

自动更新容易在后台终端里引入等待、提示框或运行版本变化。派发前在用户已经批准的配置范围中关闭自动更新，维护时再手动升级，并重新跑启动检查。

Claude Code 的通用示例：

```powershell
# 在当前启动进程中设置，供其子进程继承
$env:DISABLE_AUTOUPDATER = '1'
claude doctor
```

也可以将下段合并到个人 Claude Code 设置的 `env` 中，保留已有设置：

```json
{
  "env": {
    "DISABLE_AUTOUPDATER": "1"
  }
}
```

检查 `claude doctor` 的自动更新状态。该变量控制后台更新，手动更新命令仍可使用。[Claude Code 官方设置说明](https://code.claude.com/docs/en/setup#disable-auto-updates)

Codex、Antigravity 与其他 CLI 的安装渠道可能不同。使用包管理器固定版本，或使用该客户端当前官方支持的关闭开关；把具体设置和验证结果记录在内部启动清单。不要把 Claude 的变量照搬成所有 CLI 的通用变量。由调度服务启动时，还要检查服务进程是否继承新环境；安排重启前先确认既有任务的影响。

## 三、派发前完成目录信任

对已经授权的工作目录，先做一次受控的交互启动，完成登录和目录信任，再启动后台 Worker。确认工作目录准确、嵌套仓库与 worktree 的行为符合当前客户端规则。目录信任与 Git `safe.directory` 分别解决客户端信任和 Git 所有权检查，按实际问题配置。[Claude Code 工作区信任](https://code.claude.com/docs/en/permissions#project-allow-rules-and-workspace-trust)

Codex 的通用 TOML 形状如下，使用内部真实工作目录替换占位符，保存在个人配置中：

```toml
[projects."<WORKSPACE>"]
trust_level = "trusted"
```

Claude Code 的信任通过当前官方交互流程完成。配置格式没有稳定公开保证时，使用交互确认，避免手工伪造内部状态。[Codex 配置参考](https://developers.openai.com/codex/config-reference/)

## 四、Windows 使用 PowerShell 7

业务脚本统一从 `pwsh` 启动，路径与参数按独立数组传递，减少多层 shell 的转义问题。Herdr Core 新 shell 可在其个人 `config.toml` 中设置：

```toml
shell = ["pwsh", "-NoLogo", "-NoProfile"]
```

配置位置在 Windows 通常位于 `%APPDATA%/herdr-core/config.toml`；跨平台也受 `XDG_CONFIG_HOME` 影响。设置后新开一个受控终端，核实实际进程。

**兼容点：** Herdr Core 当前模板的 `command` 与带引号的 shell 命令通过 `sh` 执行，Windows 仍需可用的 `sh`。模板可显式调用 `pwsh -File` 执行业务脚本。安装包依赖与实际任务 shell 分别核实；避免让任务在交互 Git Bash 中等待额外初始化。[Core 模板格式与 Windows 说明](https://github.com/herdrdev/herdr-core/blob/master/docs/templates.md)

## 五、显式模型启动示例

```powershell
# 只预览参数
pwsh -NoProfile -File ./scripts/launch-worker.ps1 -Profile complex-code -Preview

# 在已经授权且准备好的执行环境中启动交互 Worker
pwsh -NoProfile -File ./scripts/launch-worker.ps1 -Profile simple-code
```

脚本读取[角色档案](../templates/profiles.json)，生成型号、深度和速度参数。权限沿用运行环境的授权设置；本脚本不安装额外命令审查器，不创建命令拦截 hook。任务范围与“只读审查”职责在任务书和运行权限中保持一致。

可信且已授权的日常执行直接推进，减少逐条命令确认。花钱、对外发言、删除等不可逆动作在具体结果可审核后交用户确认；这个边界写进任务书，由 Leader 处理业务决定。

## 六、通过 hc 派发

先在本机模板目录登记一个交互 Agent 模板，例如：

```text
---
description: Complex implementation; explicit model, effort and tier.
command: codex --strict-config --model gpt-6.1-sol -c model_reasoning_effort="xhigh" -c service_tier="fast"
---
你是执行 Worker。按任务范围实现并验证，保留原始证据。
禁止继续启动子 Agent。用户原话与 Leader 理解分别读取。
歧义在已授权范围内兼容覆盖；需要决定时向 Leader 报告。
```

保存为 `complex-code.md`。模板 header 是 Herdr 的行式格式，按上游要求填写，命令值无需再整体套引号。模板正文承载长期角色约定，当次任务附在启动参数中。

```powershell
$workspace = (Get-Location).Path
$taskText = Get-Content -LiteralPath ./templates/task.md -Raw -Encoding utf8
# 先把模板中的占位内容填成当次任务，再执行
hc run --bg --name implementation --cwd $workspace complex-code $taskText
```

核对返回值中首条任务是否送达。如果未送达，先查看启动现场，解除登录或信任提示，再向同一 Worker 补发。已经开始的 Worker 继续复用，返工也回到同一会话。[hc 命令参考](https://github.com/herdrdev/herdr-core/blob/master/docs/commands.md)

Leader 已经运行在 hc 管理的终端中时，子终端继承父关系；来自普通外部终端的启动需要额外安排父关系与回执接收入口。收到“done”后继续核对成品和验证结果。

## 七、实用的启动清单

| 检查项 | 必须看到的结果 |
| --- | --- |
| 模型、深度、速度 | 请求值明确；实际值与未知项记录清楚 |
| 自动更新 | 后台更新关闭或版本已固定 |
| 登录、信任目录 | 首次提示已经处理 |
| shell 与工作目录 | 运行进程和任务目录均正确 |
| 任务送达 | 首条任务回执明确成功 |
| 原话和权限 | 用户原话完整，读写范围明确 |
| 成品与验收 | 文件可访问，相关验证有结果 |
