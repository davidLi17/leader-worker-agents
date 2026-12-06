# AI 配图与提示词

四张 PNG 均使用内置 imagegen 工具生成，日期为 2026-12-06。原始提示词如下；图片没有使用商标 logo。各图为概念插画，精确角色与流程见 README 中的 Mermaid 图。

| 文件 | 用途 |
| --- | --- |
| [01-cover.png](01-cover.png) | 封面：用户目标、Leader、调度与 Worker |
| [02-architecture.png](02-architecture.png) | 架构：任务、回执和原话传递 |
| [03-cross-review.png](03-cross-review.png) | 智囊团：同包独立审查与交叉比较 |
| [04-intent-shortcut.png](04-intent-shortcut.png) | 残差类比：原文直达，解释独立保存 |

## 制作与复查

生成方式：内置 imagegen；未使用备用 API 或私人密钥。四图均为首次生成结果，追加生图修改次数为 0。公开副本移除了含标识字段的 PNG 溯源元数据，逐图核对像素摘要保持一致；原始生成文件保留在仓库外。已检查图中文字、角色数量、连线含义、可读性、商标与隐私，并检查 PNG 结构及元数据。

## 01-cover.png

```text
Create a polished editorial illustration for a Chinese open-source AI engineering collaboration playbook. Consistent visual family: warm ivory paper background, midnight navy outlines, teal and coral accents, subtle fine grain, modern friendly isometric objects, balanced ample space, crisp professional composition, landscape 16:9. No logos, no company marks, no watermarks, no realistic people, no personal data. Use ONLY the exact short English labels requested, spell accurately, no extra text. All information must be visually readable at README width. Cover illustration. A human goal represented by a bright coral compass card on the left, a calm leader's control desk center, a teal terminal dispatch bridge, three focused worker workshops to the right, and two small advisory observatories above. A continuous thin coral ribbon carries the original goal through the entire composition untouched; separate teal ribbons carry plans and results. Appealing architectural metaphor with depth. Title at top left exactly 'INTENT RELAY', subtitle exactly 'AI Engineering Collaboration'. Small labels exactly 'GOAL', 'LEADER', 'WORKERS'. No arrows returning final decisions to advisors.
```

## 02-architecture.png

```text
Create a polished editorial illustration for a Chinese open-source AI engineering collaboration playbook. Consistent visual family: warm ivory paper background, midnight navy outlines, teal and coral accents, subtle fine grain, modern friendly isometric objects, balanced ample space, crisp professional composition, landscape 16:9. No logos, no company marks, no watermarks, no realistic people, no personal data. Use ONLY the exact short English labels requested, spell accurately, no extra text. All information must be visually readable at README width. Conceptual architecture illustration. Arrange five clearly separated zones: at the top a human goal compass marked 'USER'; center left a single control desk marked 'LEADER'; center a terminal routing hub marked 'HERDR'; lower right three workshop modules together marked 'WORKERS'; upper right exactly two observatories together marked 'ADVISORS'. Solid teal task lines go leader to Herdr to workers, return receipt lines go workers through Herdr to leader. Dashed coral advisory lines link leader and advisors through the routing hub, making advisors optional and read only. A coral original-intent ribbon reaches both workers and advisors unchanged. Keep connections clean, avoid crossing clutter.
```

## 03-cross-review.png

```text
Create a polished editorial illustration for a Chinese open-source AI engineering collaboration playbook. Consistent visual family: warm ivory paper background, midnight navy outlines, teal and coral accents, subtle fine grain, modern friendly isometric objects, balanced ample space, crisp professional composition, landscape 16:9. No logos, no company marks, no watermarks, no realistic people, no personal data. Use ONLY the exact short English labels requested, spell accurately, no extra text. All information must be visually readable at README width. Two independent expert stations side by side reviewing exactly the same central evidence packet, then comparing findings and returning a short decision memo to a leader desk below. Left expert uses teal, right expert uses coral. Each first receives its own identical copy of one packet, represented by matching sheets with identical small diagrams, then dotted comparison lines join their findings. A circular thin visual path implies at most two review cycles. Large title exactly 'CROSS REVIEW'. Short labels exactly 'SAME EVIDENCE', 'INDEPENDENT', 'COMPARE', 'LEADER DECIDES'. Advisors have pens and magnifiers, no tools that implement changes. No exact model names.
```

## 04-intent-shortcut.png

```text
Create a polished editorial illustration for a Chinese open-source AI engineering collaboration playbook. Consistent visual family: warm ivory paper background, midnight navy outlines, teal and coral accents, subtle fine grain, modern friendly isometric objects, balanced ample space, crisp professional composition, landscape 16:9. No logos, no company marks, no watermarks, no realistic people, no personal data. Use ONLY the exact short English labels requested, spell accurately, no extra text. All information must be visually readable at README width. Scientific educational visual explaining an original-intent shortcut inspired by a residual connection. Wide horizontal left-to-right composition. At left one coral original message card labeled 'x'. Two branches split. Top direct coral route passes unmodified through a clearly marked 'x1' waypoint into the final bundle. Lower teal route passes through three interpretation stations and is labeled 'F(x)'. At right both branches join inside one large transparent folder showing two separate sheets side by side, original coral sheet and teal interpretation sheet. Large title exactly 'ORIGINAL INTENT'. Equation exactly 'y = x + F(x)'. Caption exactly 'Keep the original. Add interpretation.' The coral route must visibly bypass all interpretation stations; the final folder preserves both documents separately, no literal mixing of text. No neural network proof claims.
```
