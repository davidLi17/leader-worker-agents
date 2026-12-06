# 审核后的 GitHub 发布

当前仓库仅完成本地准备。主会话向用户展示成品并安排发布后，再执行下面的命令。实际执行前确认登录账号与目标名称，避免发布到错误账号。

## 发布前复查

```powershell
git status --short
git log -1 --oneline
git remote -v
python ./scripts/check_repo.py --history
gh auth status
```

首轮发布前本地工作区应干净、没有远程配置，检查通过。用户特定隐私词表保存在仓库外，内部核验时通过 `--deny-file` 传入；公开报告只记录类别和数量。

## 待用发布命令

从 `intent-relay` 仓库根目录运行：

```powershell
gh repo create intent-relay --public --source=. --remote=origin --description 'AI engineering collaboration with original intent, focused workers, and cross review' --push
```

需要发布到组织时，将仓库名改成 `<OWNER>/intent-relay`。该命令会创建公开仓库、登记 origin 并推送本地提交。[GitHub CLI 官方参数说明](https://cli.github.com/manual/gh_repo_create)

## 发布后验收

核对远程 URL、公开可见性、默认分支、commit 与本地一致，打开 README 检查四张图片、中文排版、相对链接和 Mermaid 图。记录真实仓库链接、发布环境和验证结果后，才能把交付状态改为“已发布”。

仓库讨论与问题跟踪可在发布后使用 GitHub Issues；本轮没有创建任何远程议题，因此没有议题链接。
