# Leader-Worker Agents · AI 研发协作实践与开源工具

![把原始目标传给每一位协作者](assets/01-cover.png)

**Opus 常驻，Fable 按需咨询，GPT 全家桶负责执行，你掌握最终决策权。**

用户定方向，Leader 派活和验收。Herdr 承接独立终端与任务交接。每位 Worker 都能读到用户原话。小改动由开发自测后交付，大改动才请两位架构师各出一版方案。

## 一、为什么需要这套协作方式

一个 AI 从需求分析一路做到排障，脑中会逐渐堆满源码、工具输出、失败命令和截图。下一次做判断时，最初的目标已经埋在细节里。另一个常见问题是传话：用户说“保留筛选条件”，到第三次转述时只剩“优化列表”，Worker 很努力，结果仍然偏离要求。

我们让执行过程留在独立会话，Leader 接收结论、成品和证据索引；每一份交接材料都逐字携带用户原话，Leader 的理解单独放置。这样既能减少主会话的执行噪声，也能保留任务方向。

## 二、整体架构

![用户定方向，Leader 通过 Herdr 派活，顾问按需参与](assets/02-architecture.png)

```mermaid
flowchart TB
    U[用户] -->|目标和约束| L[常驻 Leader · Claude Opus 5.5]
    L -->|交付或请用户取舍| U
    L -. 按需咨询 .-> F[首席技术顾问 · Claude Fable 5.2]
    F -. 建议或接管 Leader .-> L
    L -->|派活| H[Herdr：独立终端与任务交接]
    H -->|简短回执| L
    subgraph W [Worker 独立会话]
        R[调研 · GPT-6.1 Terra]
        A[架构师 A · GPT-6.3 Astra]
        B[架构师 B · GPT-6 Astra]
        D[开发 · GPT-6.3 Astra]
        T[测试 · GPT-6.3 Astra]
    end
    H -->|按需分派| W
    W -->|结论、成品、证据索引| H
    U ==>|逐字原话| W
    U ==>|咨询时附原话| F
```

| 角色 | 负责什么 | 交付什么 |
| --- | --- | --- |
| 用户 | 定方向，作最终决定 | 目标、限制和关键取舍 |
| 常驻 Leader | 选人、定方案、派活、验收 | 计划和交付结果 |
| 首席技术顾问 | 帮 Leader 判断难题 | 建议、依据和风险 |
| 架构师 A | 独立设计 | 方案 A 和代价 |
| 架构师 B | 读同一份材料，独立设计 | 方案 B 和代价 |
| 开发工程师 | 实现方案并自测 | 改动和自测结果 |
| 调研工程师 | 复现问题，核实原因 | 事实、证据和未解问题 |
| 测试工程师 | 在大活或高风险部署交付前走一遍实际流程 | 操作步骤、结果和发现的问题 |

Herdr 启动与保留终端、传递任务与状态，提供派发回执和可恢复执行入口。详细分工见[架构与职责](docs/01-architecture.md)。

## 三、模型怎么选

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

默认用标准速度。只有用户坐在电脑前等结果，且没要求保持标准速度时，才开 Fast。思考强度单独设置。具体参数见[模型与档位](docs/02-model-routing.md)和[五个 Worker 档案](templates/profiles.json)。

选型参考 [AI 十项全能排行榜（作者自定义权重）](https://octathlon.wendystars.com/decathlon/leaderboard/?w=15.5,30,10,0,10,30,0,0,10,30)：数学推理 15.5、性能优化 30、算法对抗 10、空间推理 0、几何建模 10、交互应用 30、游戏开发 0、物理模拟 0、视觉渲染 10、系统架构 30。这次由 GPT-6.3 Astra 接替 GPT-6.2 Astra，与 GPT-6 Astra 分别出方案。

### 没有 Claude 时怎么配

| 常驻 Leader（High） | 首席技术顾问（High，极端疑难用 XHigh） |
| --- | --- |
| GPT-6.3 Astra（Codex） | Gemini 4 Neon（Antigravity） |
| Gemini 4 Neon（Antigravity） | GPT-6.3 Astra（Codex） |

建议 Leader 和顾问选不同的模型，保留两种视角。Gemini 4 Neon 的 High 档模型标识是 `gemini-4-neon-high`。第五节的四条原则照用，表中的 Leader 接替 Opus，顾问接替 Fable。

## 四、一次任务怎么走完

| 活有多大 | 怎么走 |
| --- | --- |
| 小活，改文案或修原因明确的错误 | Leader 直接派开发，开发自测，Leader 验收后交付。 |
| 中等活，还没查清原因 | 调研先复现并找出原因，Leader 定方案，开发实现并自测。 |
| 大活，跨模块、改架构或返工代价大 | 调研整理事实，两位架构师各出一版方案。Leader 比较，分歧大就问 Fable。定案后可派三位开发并行，交付前由测试工程师实测。 |

```mermaid
flowchart TD
    S[保存用户原话和验收条件] --> P{Leader 判断任务大小}
    P -->|小活| D[开发实现并自测]
    P -->|中等活| R[调研查清原因]
    R --> L[Leader 定方案]
    P -->|大活| E[调研整理同一份事实]
    E --> A[架构师 A 独立设计]
    E --> B[架构师 B 独立设计]
    A --> C{Leader 比较两版方案}
    B --> C
    C -->|分歧小| L
    C -->|分歧大| F[咨询 Fable]
    F --> L
    L --> D
    D --> Q{大活或高风险部署？}
    Q -->|是| T[测试工程师走一遍实际流程]
    Q -->|否| V[Leader 对照原话验收]
    T --> V
    V --> Z[交付给用户]
```

**只有大活和 Persona 部署这类出错代价高的任务，才单独派测试工程师。** 涉及页面时，交付前亲自打开页面，点一遍关键功能，确认结果符合预期。其余任务由开发自测。

每份[任务书](templates/task.md)都写清用户原话、Leader 理解、权限、模型与档位、验收条件和回执要求。改变目标、花钱、对外发言或删除数据前，先让用户确认。完整例子见[任务流程](docs/03-workflow.md)。

## 五、两位架构师怎么分工，何时请 Fable

![两位架构师根据同一份事实独立设计，Leader 比较方案并按需咨询 Fable](assets/03-cross-review.png)

调研工程师把用户原话、已核实的事实和证据放进[同一份材料](templates/fact-pack.md)。两位架构师各自按[方案模板](templates/advisory.md)写出做法、风险和代价，再互看结论。Leader 比较两版方案。缺证据就让调研补齐，同步给双方。Fable 平时只给建议，是否请它介入看这四种情况。

1. 日常任务，Opus 独立管理。
2. 重大决策，Opus 单独咨询 Fable High。
3. 极端疑难问题，咨询 Fable XHigh。
4. 持续、多轮的高难度决策，Fable 直接接管 Leader。

## 六、原话直连：借用残差连接的画面

![原始意图 x 绕过解释环节，与 F(x) 分开保存在最终材料中](assets/04-intent-shortcut.png)

想象传话时始终夹着用户的原纸条。每一层可以写批注，下一层收到时仍然看得到原文。借用残差连接 `y = x + F(x)` 的画面：`x` 是用户原话，`F(x)` 是 Leader 的解释和计划，原文经过“×1”直连到每位 Worker 和受咨询的顾问。

落地时保存两个独立区块：**用户原话（逐字）**、**Leader 理解（可修订）**。每次交接都附原文，验收时逐项回到原始约束。“加号”表达两份材料共同交付；文本保持分开。数据处理不等式提供“连续转述可能损失信息”的理解背景，适用条件和类比说明见[原话直连](docs/04-intent-shortcut.md)。

## 七、从最小可用配置开始

1. 为任务准备独立工作目录，首次启动时完成目录信任、登录和版本核对。
2. 关闭子 Agent 命令行工具（Command Line Interface，CLI）的自动更新，避免执行中途弹出更新提示；留出维护窗口手动升级。
3. Windows 业务脚本使用 PowerShell 7，检查实际启动的 shell。Herdr Core 模板的 `sh` 依赖单独处理。
4. 显式选择模型、思考深度、速度档位，再核对 Worker 启动回执。
5. 用任务模板派活，执行会话保留原始日志，Leader 接收简短回执与证据索引。
6. 只运行与改动相关的验证；部署任务要验证真实环境与用户可见效果。

配置示例参考 hc 与 Codex 官方文档，详见[实操配置](docs/05-operations.md)。本仓库不会修改读者机器上的全局设置。

```powershell
# 从仓库根目录运行：预览显式模型参数，不启动 Agent
pwsh -NoProfile -File ./scripts/launch-worker.ps1 -Profile developer -Preview

# 检查内容、隐私、图片结构与本地链接
python ./scripts/check_repo.py
```

## 八、文档与复用入口

| 内容 | 入口 |
| --- | --- |
| 原始诉求与解释分离示例 | [最初的用户原话](docs/00-origin.md) |
| 角色分工与上下文管理 | [整体架构](docs/01-architecture.md) |
| 模型、档位与启动回执 | [模型路由](docs/02-model-routing.md) |
| 三种流程与交付案例 | [任务流程](docs/03-workflow.md) |
| 残差类比与信息损失 | [原话直连](docs/04-intent-shortcut.md) |
| CLI、信任、更新与 Windows | [实操配置](docs/05-operations.md) |
| 常见故障与处理方法 | [踩坑经验](docs/06-pitfalls.md) |
| 选型参考与公开依据 | [来源](docs/07-sources.md) |
| 派活、方案、事实包、交付 | [task](templates/task.md) · [advisory](templates/advisory.md) · [fact-pack](templates/fact-pack.md) · [receipt](templates/receipt.md) |
| AI 配图提示词与来源 | [图片说明](assets/README.md) |

## English summary

The OWNER has the final say. Claude Opus 5.5 (High) leads day to day and delegates through Herdr. Each handoff keeps the user's exact words separate from the Leader's interpretation. Opus consults Claude Fable 5.2 privately on major decisions (High) or exceptionally hard problems (XHigh). Fable takes over as Leader for sustained, difficult decisions across multiple rounds. If Claude is unavailable, either Gemini 4 Neon (Antigravity) or GPT-6.3 Astra (Codex) can serve as Leader or chief technical advisor, ideally with a different model in each role.

For small fixes, a developer (GPT-6.3 Astra, High) implements and checks the change. For medium tasks, a researcher (GPT-6.1 Terra, XHigh) first finds the cause so the Leader can choose a fix. For large tasks, two architects (GPT-6.3 Astra and GPT-6 Astra, both High) independently propose designs from the same evidence. The Leader compares them and consults Fable on major disagreements. Three developers can work in parallel. Only large tasks and high-risk deployments such as Persona get a dedicated tester (GPT-6.3 Astra, Medium) to walk through the key actions before delivery.

Standard speed is the default. Use Fast only when the user is waiting at the computer and has not opted out.

## 许可

仓库原创文本、示例脚本与配图按 [MIT License](LICENSE) 提供。外部链接对应项目使用各自许可。配图由 AI 生成，制作信息见[图片说明](assets/README.md)。
