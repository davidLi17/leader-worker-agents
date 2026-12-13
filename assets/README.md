# AI 配图与提示词

前 3 张图用 Codex 内置 imagegen 在各自的上一版原图（提交 `a7fba08`）上编辑。04 沿用原图和原提示词。

| 文件 | 用途 |
| --- | --- |
| [01-cover.png](01-cover.png) | 用户、常驻 Leader、技术顾问和五位 Worker |
| [02-architecture.png](02-architecture.png) | Herdr 传递任务与回执，用户原话随任务送达 |
| [03-cross-review.png](03-cross-review.png) | 两位架构师分别出方案，Leader 比较并按需咨询顾问 |
| [04-intent-shortcut.png](04-intent-shortcut.png) | 原话和解释分开保存 |

## 制作与复查

画面和牌子上的英文都由 imagegen 直接绘制。公开副本移除了含标识字段的 PNG 溯源元数据，保留原始像素。下方是各图实际使用的提示词。

## 01-cover.png

```text
Edit this existing illustrated cover in place. Preserve the 16:9 mountain village, warm ivory grain, navy serif type, teal bridges, coral ribbons, domed pavilions, waterfall, robots, and the large title "LEADER-WORKER AGENTS". Replace the italic subtitle with sky. Update the signs as follows, erasing all old role and model text. Left compass reads "OWNER". Center-left pavilion sign has "LEADER" above "Claude Opus 5.5". Place a separate smaller matching consultation plaque above and to the left of this pavilion, in the free space under the title: "ADVISOR" above "Claude Fable 5.2". Central hub stays "HERDR". The two observatories share one sign reading "ARCHITECTS" then "GPT-6.3 Astra" then "GPT-6 Astra" on three lines. Widen the right-hand tower just enough for three individual ivory plaques, one per workshop. Top: "DEVELOPER" over "GPT-6.3 Astra". Middle: "RESEARCHER" over "GPT-6.1 Terra". Bottom: "TESTER" over "GPT-6.3 Astra". Keep the workshop robots visible. Render all lettering directly, large and sharp, with the exact capitalization, decimals, hyphens and spaces given. Only these signs and title. No explanatory small print, no logos or watermark.
```

## 02-architecture.png

```text
Edit the supplied 16:9 architecture diagram in place. Keep its ivory paper grain, navy outlines, teal and coral colors, isometric objects, original composition, solid teal outbound and return arrows and branching coral ribbon. Replace all role and model lettering with clear, bold, correctly spelled text. The compass reads "OWNER". The left desk plaque reads "LEADER" over "Claude Opus 5.5". In the empty top left, add one separate cream plaque with a small consultation speech bubble and a dashed link to the left desk. It reads "ADVISOR" over "Claude Fable 5.2". Center terminal remains "HERDR". The two upper right observatories share one three-line plaque: "ARCHITECTS", "GPT-6.3 Astra", "GPT-6 Astra". Expand the three bottom right workshops horizontally and give each its own cream two-line plaque, aligned side by side, one beneath each workshop. From left to right: "DEVELOPER" above "GPT-6.3 Astra", "RESEARCHER" above "GPT-6.1 Terra", "TESTER" above "GPT-6.3 Astra". Give all letters space, render the exact case, punctuation, decimals and hyphens. No other words or numbers, no explanatory small print, no logos or watermark.
```

## 03-cross-review.png

```text
Edit this 16:9 illustration in place. Preserve the warm ivory paper texture, navy lettering, teal and coral desks, three people, plants, matching evidence sheets, magnifiers, central arrows and decision memo. Change the large title to "ARCHITECTS". Replace the left desk nameplate text with "GPT-6.3 Astra" and the right desk nameplate text with "GPT-6 Astra". Keep the large central labels "SAME EVIDENCE" and "COMPARE". Expand the bottom desk sign to read "LEADER" above "Claude Opus 5.5". Replace the outer dashed loop on the lower right with a short dashed consultation link from the leader desk to a separate cream speech bubble at lower right reading "ADVISOR" above "Claude Fable 5.2". The advisor is separate from the two architects. Make every label bold, legible and spelled exactly as specified, including capitalization, hyphens, spaces and decimal points. No other text, no small print, logos or watermarks.
```

## 04-intent-shortcut.png

```text
Create a polished editorial illustration for a Chinese open-source AI engineering collaboration playbook. Consistent visual family: warm ivory paper background, midnight navy outlines, teal and coral accents, subtle fine grain, modern friendly isometric objects, balanced ample space, crisp professional composition, landscape 16:9. No logos, no company marks, no watermarks, no realistic people, no personal data. Use ONLY the exact short English labels requested, spell accurately, no extra text. All information must be visually readable at README width. Scientific educational visual explaining an original-intent shortcut inspired by a residual connection. Wide horizontal left-to-right composition. At left one coral original message card labeled 'x'. Two branches split. Top direct coral route passes unmodified through a clearly marked 'x1' waypoint into the final bundle. Lower teal route passes through three interpretation stations and is labeled 'F(x)'. At right both branches join inside one large transparent folder showing two separate sheets side by side, original coral sheet and teal interpretation sheet. Large title exactly 'ORIGINAL INTENT'. Equation exactly 'y = x + F(x)'. Caption exactly 'Keep the original. Add interpretation.' The coral route must visibly bypass all interpretation stations; the final folder preserves both documents separately, no literal mixing of text. No neural network proof claims.
```
