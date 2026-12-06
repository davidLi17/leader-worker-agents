# AI 配图与提示词

四张 PNG 均使用内置 imagegen 生成，图中文字也由 imagegen 直接绘制。封面和架构图在对应角色牌子上标明具体模型。图片没有使用商标 logo；精确角色与流程见 README 中的 Mermaid 图。

| 文件 | 用途 |
| --- | --- |
| [01-cover.png](01-cover.png) | 封面：各角色及对应模型 |
| [02-architecture.png](02-architecture.png) | 架构：模型分工、任务、回执和原话传递 |
| [03-cross-review.png](03-cross-review.png) | 智囊团：同包独立审查与交叉比较 |
| [04-intent-shortcut.png](04-intent-shortcut.png) | 残差类比：原文直达，解释独立保存 |

## 制作与复查

生成方式：内置 imagegen。公开副本仅移除含标识字段的 PNG 溯源元数据，画面像素保持不变。图片复查覆盖型号拼写、角色数量、连线含义、可读性、商标、隐私与 PNG 结构。下方提示词保留各图当前版本生成时的文案。

## 01-cover.png

```text
Edit this cover illustration to add the specific models on each role's signboard. Preserve its existing warm illustrated architectural style, ivory paper grain, dark navy outlines, teal and coral palette, friendly robots, mountain village, and composition: GOAL compass at left, LEADER pavilion center-left, HERDR hub at center, three WORKERS workshops at right, two ADVISORS observatories above. Preserve the coral goal ribbons and teal task/receipt bridges. Preserve the exact large cover title 'LEADER-WORKER AGENTS' and subtitle 'AI Engineering Collaboration'. Enlarge and naturally redesign the leader, worker and advisor nameplates as necessary to hold their full model lists; maintain generous spacing and visible buildings. Generate the final image including all English lettering directly in the artwork. Use spacious integrated cream signboards and readable professionally typeset lettering. Exact role labels and model names: LEADER with two lines 'Gemini 4 Neon (Antigravity)' and 'Claude Opus 5.5 (Claude Code)'; WORKERS with two lines 'GPT-6.1 Sol' and 'GPT-6.1 Terra'; ADVISORS with two lines 'GPT-6 Astra' and 'GPT-6.2 Astra'; routing hub labeled exactly 'HERDR'. Render every model name exactly as given, keeping the hyphens, decimal points, parentheses and spaces. All words in the image must be English. Let the larger signboards fit naturally into the illustration and keep the scene readable at README width. No logos or watermarks. Keep the compass labeled 'GOAL'. Final landscape 16:9 image, including the finished text; do not leave blank signs.
```

## 02-architecture.png

```text
Edit this architecture illustration to identify the specific model choices on the corresponding role plaques. Preserve the existing warm ivory paper background, crisp navy outlines, teal and coral palette, clean isometric illustration and five-zone layout: USER compass at top center-left, LEADER desk at left, HERDR terminal hub at center, exactly two ADVISORS observatories upper-right, and three WORKERS workshops lower-right. Preserve solid teal task and receipt routes between leader, hub and workers, dashed advisory paths and the coral original-goal branches reaching advisors and workers. Expand the three relevant plaques cleanly so model lists are fully readable, with enough whitespace, leaving the objects and arrows visible. Generate the final image including all English lettering directly in the artwork. Use spacious integrated cream signboards and readable professionally typeset lettering. Exact role labels and model names: LEADER with two lines 'Gemini 4 Neon (Antigravity)' and 'Claude Opus 5.5 (Claude Code)'; WORKERS with two lines 'GPT-6.1 Sol' and 'GPT-6.1 Terra'; ADVISORS with two lines 'GPT-6 Astra' and 'GPT-6.2 Astra'; routing hub labeled exactly 'HERDR'. Render every model name exactly as given, keeping the hyphens, decimal points, parentheses and spaces. All words in the image must be English. Let the larger signboards fit naturally into the illustration and keep the scene readable at README width. No logos or watermarks. Keep the compass labeled 'USER'. Final landscape 16:9 image, including the finished text; do not leave blank signs.
```

## 03-cross-review.png

```text
Create a polished editorial illustration for a Chinese open-source AI engineering collaboration playbook. Consistent visual family: warm ivory paper background, midnight navy outlines, teal and coral accents, subtle fine grain, modern friendly isometric objects, balanced ample space, crisp professional composition, landscape 16:9. No logos, no company marks, no watermarks, no realistic people, no personal data. Use ONLY the exact short English labels requested, spell accurately, no extra text. All information must be visually readable at README width. Two independent expert stations side by side reviewing exactly the same central evidence packet, then comparing findings and returning a short decision memo to a leader desk below. Left expert uses teal, right expert uses coral. Each first receives its own identical copy of one packet, represented by matching sheets with identical small diagrams, then dotted comparison lines join their findings. A circular thin visual path implies at most two review cycles. Large title exactly 'CROSS REVIEW'. Short labels exactly 'SAME EVIDENCE', 'INDEPENDENT', 'COMPARE', 'LEADER DECIDES'. Advisors have pens and magnifiers, no tools that implement changes. No exact model names.
```

## 04-intent-shortcut.png

```text
Create a polished editorial illustration for a Chinese open-source AI engineering collaboration playbook. Consistent visual family: warm ivory paper background, midnight navy outlines, teal and coral accents, subtle fine grain, modern friendly isometric objects, balanced ample space, crisp professional composition, landscape 16:9. No logos, no company marks, no watermarks, no realistic people, no personal data. Use ONLY the exact short English labels requested, spell accurately, no extra text. All information must be visually readable at README width. Scientific educational visual explaining an original-intent shortcut inspired by a residual connection. Wide horizontal left-to-right composition. At left one coral original message card labeled 'x'. Two branches split. Top direct coral route passes unmodified through a clearly marked 'x1' waypoint into the final bundle. Lower teal route passes through three interpretation stations and is labeled 'F(x)'. At right both branches join inside one large transparent folder showing two separate sheets side by side, original coral sheet and teal interpretation sheet. Large title exactly 'ORIGINAL INTENT'. Equation exactly 'y = x + F(x)'. Caption exactly 'Keep the original. Add interpretation.' The coral route must visibly bypass all interpretation stations; the final folder preserves both documents separately, no literal mixing of text. No neural network proof claims.
```
