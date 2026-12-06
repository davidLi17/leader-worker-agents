# Leader-Worker Agents · AI 研发协作实践与开源工具

![把原始目标传给每一位协作者](assets/01-cover.png)

**让 Leader 保持判断力，让 Worker 完成执行，让用户原话一路直达。**

这套实践把用户、Leader、Herdr 调度、Worker 和按需参与的双模型智囊团组织成一个研发团队。Antigravity 中的 Gemini 4 Neon 或 Claude Code 中的 Claude Opus 5.5 都可以担任 Leader；Herdr 承接独立终端与任务交接，Worker 按任务选择模型。

仓库提供协作方案、提示词、配置示例、检查脚本和 AI 插画。每次任务是否真正投入使用，以运行环境和用户可见结果验收。

## 一、为什么需要这套协作方式

一个 AI 从需求分析一路做到排障，脑中会逐渐堆满源码、工具输出、失败命令和截图。下一次做判断时，最初的目标已经埋在细节里。另一个常见问题是传话：用户说“保留筛选条件”，到第三次转述时只剩“优化列表”，Worker 很努力，结果仍然偏离要求。

我们让执行过程留在独立会话，Leader 接收结论、成品和证据索引；每一份交接材料都逐字携带用户原话，Leader 的理解单独放置。这样既能减少主会话的执行噪声，也能保留任务方向。

## 二、整体架构

![五类角色与任务、回执和原始意图的传递](assets/02-architecture.png)

```mermaid
flowchart TB
    U[用户：目标、约束、关键取舍] --> L[Leader：理解、分派、验收]
    L --> H[Herdr：独立终端与任务交接]
    H --> W[Worker：取证、实现、验证]
    W -->|结论、成品、证据索引| H
    H -->|简短回执| L
    L -. 按需召集 .-> A[智囊团：双模型只审不干活]
    A -. 共识、分歧、反证 .-> L
    U ==>|用户原话逐字直达| W
    U ==>|用户原话逐字直达| A
    L -->|交付或关键取舍| U
```

| 角色 | 负责什么 | 交付什么 |
| --- | --- | --- |
| 用户 | 确定目标、禁区；批准目标变更和不可逆动作 | 原始诉求、关键决定 |
| Leader | 理解意图、分派任务、技术取舍、验收 | 工作计划、明确结论 |
| Herdr | 启动与保留终端、传递任务与状态 | 派发回执、可恢复执行入口 |
| Worker | 阅读原始材料、写代码、测试、取证 | 成品、事实包、验证记录 |
| 智囊团 | 对同一事实包独立审查、交叉比较 | 风险、分歧、建议与反证 |

Leader 可以查看 Worker 整理的关键证据；大量日志、图片和工具试错留在执行会话。双模型智囊团按需加入，最多两轮。详见[架构与职责](docs/01-architecture.md)。

## 三、模型怎么选

下面的模型分工是作者基于实测与评测作出的判断，按各类工作的能力、速度和成本选择。

| 工作 | 模型 / 客户端 | 思考深度 | 速度档位 |
| --- | --- | --- | --- |
| Leader 方案 A | Gemini 4 Neon / Antigravity（agy） | 显式记录当前设置 | 显式记录当前设置 |
| Leader 方案 B | Claude Opus 5.5 / Claude Code | 显式记录当前设置 | 显式记录当前设置 |
| 调研、定位、证据核实 | GPT-6.1 Terra | xhigh | Fast |
| 复杂或拿不准的代码 | GPT-6.1 Sol | xhigh | Fast |
| 简单、方案已经确定的代码 | GPT-6.1 Terra | xhigh | Fast |
| 智囊团席位 A | GPT-6 Astra | high | 显式 default |
| 智囊团席位 B | GPT-6.2 Astra | high | 显式 default |

选型参考 [AI 十项全能排行榜（作者自定义权重）](https://octathlon.wendystars.com/decathlon/leaderboard/?w=15.5,30,10,0,10,30,0,0,10,30)：数学推理 15.5、性能优化 30、算法对抗 10、空间推理 0、几何建模 10、交互应用 30、游戏开发 0、物理模拟 0、视觉渲染 10、系统架构 30。在这组权重下，GPT-6.2 Astra 第一，GPT-6 Astra 也在前列，因此作者选择它们担任智囊团。Terra 在该榜单中的分数不高，但作者实测认为它快且便宜，适合调研和思路已定的代码。

两个 Leader 方案可以分别使用。每项任务指定一位最终负责的 Leader，避免双重指挥。Fast 控制服务速度档位，思考深度单独设置。详见[模型路由](docs/02-model-routing.md)及[配置档案](templates/profiles.json)。

## 四、一次任务怎么走完

```mermaid
flowchart TD
    S[保存用户原话与验收条件] --> P[Leader 确定范围与任务档位]
    P --> W[Worker 取证并整理事实包]
    W --> Q{Leader 判断是否需要智囊团}
    Q -->|无需审查| D[Leader 选择技术方案]
    Q -->|复杂、分歧或用户点名| A[同一事实包交两位架构师独立审查]
    A --> C[交换结论、交叉比较]
    C --> R{需要第二轮补证吗}
    R -->|需要且未满两轮| E[Worker 定向补证并同步给双方]
    E --> C2[第二轮审查并收束分歧]
    C2 --> D
    R -->|可以收束| D
    D --> G{涉及目标变更或不可逆动作吗}
    G -->|是| U[用户确认具体方案]
    U --> I[Worker 实现并完成相关验证]
    G -->|否| I
    I --> V[Worker 交成品、测试和运行证据]
    V --> F[Leader 按原始目标验收]
    F --> T[交付；部署任务核验实际环境]
```

一份任务最少带上：**用户原话、Leader 理解、范围、权限、指定模型与档位、验收条件、回执要求**。Worker 对用户已经表达过方向的问题向 Leader 求解；可兼容的歧义都覆盖。目标变化、花钱、对外发言、删除等不可逆动作交用户确认。

操作示例和完整案例见[任务流程](docs/03-workflow.md)，可直接复制[派活模板](templates/task.md)。

## 五、智囊团怎么用

![同一事实包，独立分析，再交叉审查](assets/03-cross-review.png)

遇到跨模块设计、复杂故障、证据矛盾、取舍代价高，或用户点名时，Leader 召集 GPT-6 Astra high 与 GPT-6.2 Astra high。Worker 准备同一版本的事实包，逐字附上用户原话；两位架构师先独立分析，再互看结论。

Leader 提炼共同判断，用分歧补盲区。需要补证时交 Worker，双方收到相同更新。总共最多两轮，剩余分歧由 Leader 做技术决定；涉及目标和关键业务取舍时交用户。智囊团**只审不干活：只出审查意见，执行回到 Worker**；启动方式沿用运行环境。使用[智囊团模板](templates/advisory.md)和[事实包模板](templates/fact-pack.md)。

## 六、原话直连：借用残差连接的画面

![原始意图 x 绕过解释环节，与 F(x) 分开保存在最终材料中](assets/04-intent-shortcut.png)

想象传话时始终夹着用户的原纸条。每一层可以写批注，下一层收到时仍然看得到原文。借用残差连接 `y = x + F(x)` 的画面：`x` 是用户原话，`F(x)` 是 Leader 的解释和计划，原文经过“×1”直连到 Worker 与智囊团。

落地时保存两个独立区块：**用户原话（逐字）**、**Leader 理解（可修订）**。每次交接都附原文，验收时逐项回到原始约束。“加号”表达两份材料共同交付；文本保持分开。数据处理不等式提供“连续转述可能损失信息”的理解背景，其条件和类比边界见[原话直连](docs/04-intent-shortcut.md)。

## 七、从最小可用配置开始

1. 为任务准备独立工作目录，首次启动时完成目录信任、登录和版本核对。
2. 关闭子 Agent CLI 的自动更新，避免执行中途弹出更新提示；留出维护窗口手动升级。
3. Windows 业务脚本使用 PowerShell 7，检查实际启动的 shell。Herdr Core 模板的 `sh` 依赖单独处理。
4. 显式选择模型、思考深度、速度档位，再核对 Worker 启动回执。
5. 用任务模板派活，执行会话保留原始日志，Leader 接收简短回执与证据索引。
6. 只运行与改动相关的验证；部署任务要验证真实环境与用户可见效果。

配置示例参考 hc 与 Codex 官方文档，详见[实操配置](docs/05-operations.md)。本仓库不会修改读者机器上的全局设置。

```powershell
# 从仓库根目录运行：预览显式模型参数，不启动 Agent
pwsh -NoProfile -File ./scripts/launch-worker.ps1 -Profile complex-code -Preview

# 检查内容、隐私、图片结构与本地链接
python ./scripts/check_repo.py
```

## 八、文档与复用入口

| 内容 | 入口 |
| --- | --- |
| 原始诉求与解释分离示例 | [最初的用户原话](docs/00-origin.md) |
| 角色边界与上下文管理 | [整体架构](docs/01-architecture.md) |
| 模型、档位、升级与回执 | [模型路由](docs/02-model-routing.md) |
| 端到端案例与智囊团触发条件 | [任务流程](docs/03-workflow.md) |
| 残差类比与信息损失 | [原话直连](docs/04-intent-shortcut.md) |
| CLI、信任、更新与 Windows | [实操配置](docs/05-operations.md) |
| 常见故障与处理方法 | [踩坑经验](docs/06-pitfalls.md) |
| 选型参考与公开依据 | [来源](docs/07-sources.md) |
| 派活、审查、事实包、交付 | [task](templates/task.md) · [advisory](templates/advisory.md) · [fact-pack](templates/fact-pack.md) · [receipt](templates/receipt.md) |
| AI 配图提示词与来源 | [图片说明](assets/README.md) |

## English summary

This playbook describes a practical approach to AI engineering collaboration. A Leader preserves the goal, delegates execution through Herdr, and accepts verifiable receipts from Workers. An optional two-model advisory team reviews the same evidence independently before comparing findings. Advisors provide review findings, and execution stays with Workers. Every handoff carries the user's original words verbatim alongside the Leader's interpretation. The repository includes Chinese documentation, reusable prompts, explicit model profiles, validation utilities, and AI-generated illustrations.

## 许可

仓库原创文本、示例脚本与配图按 [MIT License](LICENSE) 提供。外部链接对应项目使用各自许可。配图由 AI 生成，制作信息见[图片说明](assets/README.md)。
