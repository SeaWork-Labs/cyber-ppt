# 8 套商务配色方案（精确 HEX）

阶段 3 视觉蓝图使用。所有方案均以**浅色内容页背景**（白 / 极浅面板）保证可读性，深色仅用于标题条、强调块与图表主色。每套含 7 个角色色，供 python-pptx 直接赋值。

通用角色说明：
- `primary`：主色，用于标题条、关键结论块、图表主序列。
- `secondary`：辅助色，用于次级序列、分隔线。
- `accent`：强调色，用于高亮单点、箭头、重点数字。
- `bg_light`：内容页背景（正文区）。
- `bg_panel`：浅色面板底（图表区 / 卡片底）。
- `text_dark`：正文深色字。
- `text_muted`：注释 / 页脚灰字。

---

## 1. 深蓝 Deep Navy（麦肯锡经典蓝，通用首选）
| 角色 | HEX |
|------|-----|
| primary | `#003A70` |
| secondary | `#0064B0` |
| accent | `#4DA3FF` |
| bg_light | `#FFFFFF` |
| bg_panel | `#F2F6FB` |
| text_dark | `#1A1A1A` |
| text_muted | `#5A6472` |
> 适用：通用咨询汇报、战略、财务。最稳妥，不挑场景。

## 2. 黑金 Black Gold（高端、庄重）
| 角色 | HEX |
|------|-----|
| primary | `#1A1A1A` |
| secondary | `#C9A24B` |
| accent | `#E8C874` |
| bg_light | `#FFFFFF` |
| bg_panel | `#F7F4EC` |
| text_dark | `#1A1A1A` |
| text_muted | `#6B6256` |
> 适用：年度总结、品牌发布、董事会材料。

## 3. 勃艮第红 Burgundy（警示、变革、医疗）
| 角色 | HEX |
|------|-----|
| primary | `#6E1423` |
| secondary | `#9E2A2B` |
| accent | `#C75146` |
| bg_light | `#FFFFFF` |
| bg_panel | `#F7EEEF` |
| text_dark | `#2A1A1C` |
| text_muted | `#6E4A4E` |
> 适用：风险预警、组织变革、医药健康。

## 4. 深灰 Dark Gray（中性、科技、工程）
| 角色 | HEX |
|------|-----|
| primary | `#2B2B2B` |
| secondary | `#555555` |
| accent | `#8C8C8C` |
| bg_light | `#FFFFFF` |
| bg_panel | `#F0F0F0` |
| text_dark | `#1F1F1F` |
| text_muted | `#595959` |
> 适用：技术白皮书、工程复盘、产品评审。

## 5. 藏青 Prussian Navy（沉稳、金融）
| 角色 | HEX |
|------|-----|
| primary | `#14213D` |
| secondary | `#1B3A5B` |
| accent | `#3D7BBE` |
| bg_light | `#FFFFFF` |
| bg_panel | `#EEF2F7` |
| text_dark | `#14213D` |
| text_muted | `#4A5870` |
> 适用：投融资、宏观经济、金融机构汇报。

## 6. 墨绿 Forest Green（可持续、农业、能源）
| 角色 | HEX |
|------|-----|
| primary | `#1B4332` |
| secondary | `#2D6A4F` |
| accent | `#52B788` |
| bg_light | `#FFFFFF` |
| bg_panel | `#ECF4EF` |
| text_dark | `#143028` |
| text_muted | `#4A6358` |
> 适用：ESG、农业科技、新能源、环保。

## 7. 紫灰 Purple Slate（创新、消费、数字化）
| 角色 | HEX |
|------|-----|
| primary | `#3C2A5A` |
| secondary | `#5E4B8B` |
| accent | `#9B8BC4` |
| bg_light | `#FFFFFF` |
| bg_panel | `#F1EDF7` |
| text_dark | `#2A1F3D` |
| text_muted | `#5A506E` |
> 适用：消费品牌、数字化转型、创新业务。

## 8. 暖棕 Warm Bronze（地产、制造、传统行业）
| 角色 | HEX |
|------|-----|
| primary | `#5C3D2E` |
| secondary | `#8A5A44` |
| accent | `#C08552` |
| bg_light | `#FFFFFF` |
| bg_panel | `#F6EFE9` |
| text_dark | `#3A271E` |
| text_muted | `#6E5849` |
> 适用：房地产、制造业、供应链、传统行业复盘。

---

## 配色使用纪律
- 单页主色不超过 2 个（primary + secondary），accent 仅用于 1–2 处高亮。
- 图表序列色优先 `primary → secondary → accent → text_muted` 顺序取用，保证同套内协调。
- 正文深色字务必满足对比度：在 `bg_light` / `bg_panel` 上对比度 ≥ 4.5:1。
- 深色背景（如封面 / 章节隔页）可用 `primary` 铺底，`bg_light` 反白字。
