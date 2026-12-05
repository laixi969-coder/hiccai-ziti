# hiccai-ziti V0.6

原始提示词驱动的中文艺术手写字与书法字标资料包。共 **23 个完整不同案例**、**18 类风格索引**（沿用 V0.5 的 16 个原案例、16 张保留参考图与 11 类原风格，保留原空缺；V0.6 新增 7 个千字级案例 `C018`—`C024` 与 7 类新风格 `S009-A`—`S011-B`，覆盖小红书手写封面体、苍劲金石/榜书书法体与瘦金冷锋/流云游丝飘逸体）。默认透明独立艺术字，颜色、比例和构图自主适配。

## 使用

支持技能目录的宿主：使用整个文件夹，从 [SKILL.md](SKILL.md) 开始。不需要安装特定平台或指定模型。只支持文档/文本的宿主：使用 [portable-prompt.md](portable-prompt.md)，附上所选案例 `original-prompt.md` 的完整字体正文；有生成工具则生成，没有则输出完整提示词。参考图可选，纯提示词测试及 V0.6 新增案例可直接纯提示词驱动。

案例字体正文保留详细笔触、逐字设计、构图和针对字体的负面限制；删除历史操作、固定海报比例、摄影、辅助英文与印章等。原文片段与生成时的新文案适配分开处理，不将旧例文案带入成图。V0.3 审美文件原样保存，用于成品评审，解释见 [references/review-use.md](references/review-use.md)。

## 文件

- [SKILL.md](SKILL.md)：入口与执行原则。
- [references/cases.md](references/cases.md)、[references/styles.md](references/styles.md)：人工索引；[manifest.json](manifest.json)、[references/styles.json](references/styles.json)：对应机器索引。
- `cases/`：每例一份字体正文、迁移入口及校验记录（沿用 V0.5 编号并保留原空缺，加 V0.6 新增 `C018`—`C024`）。
- `assets/`：V0.4 保留的 16 张整海报 JPEG 参考（字节不变）；`C018`—`C024` 参考图待补齐。
- [scripts/validate_package.py](scripts/validate_package.py)：Python 3 标准库校验，不依赖操作系统或图像服务。
- [tests/v06-acceptance.md](tests/v06-acceptance.md)、[tests/validation.json](tests/validation.json)：验收范围与本包实际结果。

在解压后的文件夹运行 `python3 scripts/validate_package.py`（Windows 可用 `py -3 scripts/validate_package.py`）。可追加 `--zip 压缩包路径` 校验压缩包完整性及小于 20,000,000 字节。无需运行脚本也可以阅读和使用全部文本。

本次交付验证文件、正文哈希、索引一致性和无断链，不包含新生成的测试图片，不宣称模型效果或透明生成已经验收。
