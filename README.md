# hiccai-ziti · V0.6

**原始提示词驱动的中文艺术手写字与书法字标 Skill**。收录 **23 个完整不同案例**、**18 类风格索引**（沿用 V0.5 的 16 例原案例与 16 张参考图，保留原空缺；V0.6 新增 7 例千字级纯字体正文 `C018`—`C024`，覆盖小红书手写封面体、苍劲金石/榜书书法体与瘦金冷锋/流云游丝飘逸体）。默认交付独立透明背景艺术字，颜色、比例与构图按文案自主适配。

---

## 一图看懂全部风格（总览图鉴）

![hiccai-ziti V0.6 字体风格总览图鉴](docs/gallery-overview.jpg)

> 记不住编号也没关系：只发文案时，Agent 会按 [选型路由](references/selector.md) 先给出 **3 个差异明显的风格候选**，回复 `1 / 2 / 3` 即可，告别盲选随机。

---

## 快速上手：怎么指定其中一种风格？

### 1. Coding Agent（Antigravity / Claude Code / Codex / Cursor）

```bash
git clone https://github.com/laixi969-coder/hiccai-ziti.git ~/.claude/skills/hiccai-ziti
```

直接用自然语言指定编号、风格名或场景：
- **按案例编号**：`用 hiccai-ziti 的 C021 风格，帮我写「天地有大美而不言」，仅输出完整提示词`
- **按风格编号**：`用 hiccai-ziti 的 S009-A，把「普通人也能做好的第一件事」做成小红书封面透明字`
- **按大白话场景**：`用 hiccai-ziti 给我的仙侠海报写「青锋出鞘，踏雪寻梅」，瘦金冷锋风格，冰白色`
- **不指定风格（3 选 1 确认）**：`用 hiccai-ziti 帮我写「山海皆可平」，先推荐 3 个风格给我选`

### 2. 即梦 / 豆包 / 扣子等平台
- **即梦普通文生图**：先让 Coding Agent（或用 [portable-prompt.md](portable-prompt.md) + 目标案例 `original-prompt.md` 喂给任意对话模型）把你的新文案迁移成完整提示词，再粘贴进即梦出图；选 `C001`—`C017` 时可顺手上传对应 `assets/C0xx.jpg` 作笔触参考。
- **支持上传 Skill 包的平台**：将本仓库打包为 ZIP（排除 `.git`，小于 20 MB）直接上传，从根目录 [SKILL.md](SKILL.md) 入口触发。

---

## 按场景挑选风格画廊

### 1. 小红书爆款封面手写系（V0.6 新增 · 纯提示词驱动）

| 案例 | 风格编号与名称 | 示例文案 | 笔触与适用场景 | 字体正文 |
|---|---|---|---|---|
| `C018` | `S009-A` 小红书粗软头马克笔手账体 | 把日子过成喜欢的样子 | 粗软头圆胖钝头、实心饱满、缩略图极清晰（干货/种草/手账） | [读取](cases/C018/original-prompt.md) |
| `C019` | `S009-B` 小红书盐系钢笔摘抄体 | 慢一点，好花不怕晚 | 0.7mm 硬笔行楷、轻顿切角、空气感留白（读书/盐系/情感） | [读取](cases/C019/original-prompt.md) |
| `C020` | `S009-C` 小红书情绪涂鸦高亮体 | 别内耗！去吹晚风 | 粗斜头荧光马克笔、强大小跳跃与倾角（情绪钩子/反差观点） | [读取](cases/C020/original-prompt.md) |

### 2. 苍劲有力书法与大片榜书系

| 案例 | 风格编号与名称 | 样图预览 | 笔触与适用场景 | 字体正文 |
|---|---|---|---|---|
| `C021` | `S010-A` 苍劲金石枯笔行楷 | *V0.6 新增（样图待补）* | 魏碑金石方笔切入、刀削折角、古松苍茫枯墨飞白（武侠/历史/茶酒） | [读取](cases/C021/original-prompt.md) |
| `C022` | `S010-B` 沉雄豪放榜书大字 | *V0.6 新增（样图待补）* | 大斗笔中锋饱墨重笔、厚墨如山、粗犷裂锋（电影片名/节气/压场大字） | [读取](cases/C022/original-prompt.md) |
| `C006` | `S004` 苍劲宽笔行草体 | <img src="assets/C006.jpg" width="120" /> | 扁平刷痕、力量与轻盈兼具、横向舒展（杂志封面/古意诗句） | [读取](cases/C006/original-prompt.md) |
| `C010` | `S007` 狂放破锋大字书法 | <img src="assets/C010.jpg" width="120" /> | 极端粗细反差、干笔破锋、纵向张力（当代东方艺术展/先锋大字） | [读取](cases/C010/original-prompt.md) |

### 3. 强风格化飘逸与游丝连笔系

| 案例 | 风格编号与名称 | 样图预览 | 笔触与适用场景 | 字体正文 |
|---|---|---|---|---|
| `C023` | `S011-A` 瘦金冷锋仙侠飘逸体 | *V0.6 新增（样图待补）* | 瘦硬细锋、竹节鹤膝锐利顿挫、长剑竖锋（仙侠/悬疑/清冷东方） | [读取](cases/C023/original-prompt.md) |
| `C024` | `S011-B` 流云游丝大草飘逸体 | *V0.6 新增（样图待补）* | 长锋柔毫大弧回环、绸带式跨字游丝牵连（古风音乐/写意大字） | [读取](cases/C024/original-prompt.md) |
| `C008` | `S005` 签名式自由连笔体 | <img src="assets/C008.jpg" width="120" /> | 纤细柔软长线、连续运笔、跨字自然衔接（轻盈短句/设计师签名标） | [读取](cases/C008/original-prompt.md) |

### 4. 独立电影行草、纤细手写与软笔治愈系

| 案例 | 风格编号与名称 | 样图预览 | 笔触与适用场景 | 字体正文 |
|---|---|---|---|---|
| `C001` | `S001-A` 飘逸飞白行草体 | <img src="assets/C001.jpg" width="120" /> | 高挑中细主线、局部宽起笔、长锋拉丝（另含 [C011](cases/C011/original-prompt.md)、[C016](cases/C016/original-prompt.md)、[C017](cases/C017/original-prompt.md)） | [读取](cases/C001/original-prompt.md) |
| `C004` | `S001-B` 清冷细锋行草体 | <img src="assets/C004.jpg" width="120" /> | 细锋、局部突然加宽、锐利飞白与疏朗孤独感 | [读取](cases/C004/original-prompt.md) |
| `C014` | `S001-C` 浪漫干刷行草体 | <img src="assets/C014.jpg" width="120" /> | 宽扁笔触与连续细牵丝交替、三行错落（另含 [C005](cases/C005/original-prompt.md)） | [读取](cases/C014/original-prompt.md) |
| `C002` | `S002` 纤细自由手写体 | <img src="assets/C002.jpg" width="120" /> | 高瘦秀丽笔细线、轻微干擦、青春告别情绪长句 | [读取](cases/C002/original-prompt.md) |
| `C003` | `S003-A` 稚拙手绘软笔体 | <img src="assets/C003.jpg" width="120" /> | 圆润略笨拙起笔、柔软治愈走势、手绘不完美 | [读取](cases/C003/original-prompt.md) |
| `C007` | `S003-B` 清秀日记软笔体 | <img src="assets/C007.jpg" width="120" /> | 中细柔软笔性、清秀松弛、书信诗歌杂志感 | [读取](cases/C007/original-prompt.md) |
| `C009` | `S006` 实验性汉字艺术字标 | <img src="assets/C009.jpg" width="120" /> | 纵横字形互补、极简重构、交织成整体图形（2—3 字短标） | [读取](cases/C009/original-prompt.md) |
| `C013` | `S008` 先锋弹性艺术行草 | <img src="assets/C013.jpg" width="120" /> | 宽厚起笔骤然收细、强跨字穿插与夸张拖尾（另含 [C015](cases/C015/original-prompt.md)） | [读取](cases/C013/original-prompt.md) |

---

## 目录结构与维护脚本

- [SKILL.md](SKILL.md)：Skill 入口与执行原则。
- [references/selector.md](references/selector.md)：场景路由表与未指定风格时的 3 选 1 确认规则。
- [references/cases.md](references/cases.md)、[references/styles.md](references/styles.md)：人工完整索引；[manifest.json](manifest.json)、[references/styles.json](references/styles.json)：机器索引。
- [references/transfer.md](references/transfer.md)、[references/execution.md](references/execution.md)、[references/review-use.md](references/review-use.md)：迁移规则、跨平台透明交付与 V0.3 成品审美评审说明。
- `cases/`：全部 23 例字体正文、迁移入口与校验审计记录；`assets/`：16 张 V0.4 保留参考图；`docs/gallery-overview.jpg`：23 案例总览图鉴。
- [scripts/validate_package.py](scripts/validate_package.py)：Python 3 标准库静态校验（运行 `python3 scripts/validate_package.py`，可追加 `--zip 压缩包路径`）。
- [scripts/build_gallery.py](scripts/build_gallery.py)：后续补齐 `assets/C018.jpg`—`C024.jpg` 后，运行 `uv run --with pillow python3 scripts/build_gallery.py` 即可自动重新拼出总览图鉴。
- [tests/v06-acceptance.md](tests/v06-acceptance.md)、[tests/validation.json](tests/validation.json)：静态验收范围与实际校验结果。
