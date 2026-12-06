# 最初的用户原话

这里保留提出这套开源方案的原始诉求，展示“原话直连”怎样落地。运行时，Worker 和智囊团收到的任务材料也要包含当次用户原话。

## 用户原话（逐字）

```text
关于“AI 研发协作实践与开源工具”,我之前其实做过一套类似的东西：
1. 模型架构：antigravity 的主模型是 Gemini 4,neon claude 的主模型是 Claude  opus 5.5.
2. 协作模式：让它们担任 Leader,采用 Leader-Worker 模式,中间用 Herder 做调度,并且配备一个智囊团.
希望你能针对这一整套东西出一个方案,并把它弄到 GitHub 上建一个仓库开源.仓库里需要存一些图片,README 里面也要放一些图片（可以用 AI 的 image generation 功能生成）.
```

## Leader 理解（解释区）

- 将 `neon` 理解为前一句模型名称的一部分：Antigravity 的 Gemini 4 Neon。
- 将 `claude` 理解为 Claude Code 客户端，主模型为 Claude Opus 5.5。
- 将 `Herder` 理解为 Herdr；实操章节以 Herdr Core 的 `hc` 为主，单独指出旧版命令差异。
- 两套客户端都可以担任 Leader，每项任务明确最终负责人。

上述解释可以修订，用户原话保持原样。

## 作者补充（逐字）

```text
模型分工这一块,你也要相信我的判断和决策
```

```text
不用限制以只读方式启动
```

模型分工采用作者基于实测与评测的选择；智囊团的职责是只审不干活，执行回到 Worker。
