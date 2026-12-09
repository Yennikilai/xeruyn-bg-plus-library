# XERUYN BG Plus Creative Scene Library v2.0 — 状态 (2026-12-08)

## 已完成
- data/catalog_modules.json：A12 B10 C12 D12 E10 F10 G14 共80个模块 + data/creative_combos_H.json：H01-H12 共12组合 = 92项（H12已补齐，Direction Approved，素材未制作）
- data/studio_spec_inherited.json、hard_rules.json：Q01-Q15 继承规范与硬约束
- data/approved_backgrounds_6.json：Y01 Y06 N01-N04（仅方向批准，files_verified=false，无SHA-256）
- select_scene.py：real/creative双路线选择，按topic匹配，cooldown轮换，历史写入 history/usage.jsonl
- tests/test_catalog.py：通过（数量、引用完整性、轮换、H12排除）。build_catalog.py 可重新生成数据。

## 未完成 / 缺失（未伪造）
1. 本地未找到：Brand Identity、A12 Archive、AF-001 Face Master/SixView、BG-A01 规范文件、Q01-Q15访谈记录、6张已通过背景图、Q14 v1.0/Plus v2.0（79项）、CLAUDE.md/HANDOFF.md/Skills清单。已授权文件夹只含 D03 练习视频。需要用户连接存放这些资料的文件夹。
2. BG-H12 的 Q14 联动用户未提供，q14_links=null，待补。
3. Q14联动目前仅存ID（T/D/L/M），未与79项明细核对。
4. 实际背景图渲染、AF-001合成测试、Skills核验、动作能力测试均未开始（依赖上述素材）。
5. tests/_leftover_test_history_deletable.jsonl 为测试遗留，可手动删除。

## v2.1 升级记录 (2026-12-08 下午)
- 已读 BG_Plus_Creative_Scene_Library_v2.1.md 标题结构、H类、§35，HANDOFF.md、MISSING_ASSETS.md，登记表684行统计。A–G模块标题与编号与本目录一致，H01–H12模块组合与v2.1一致。
- Q14仓库已授权并读取Catalog：79项（T19/D18/L21/M21）。H01–H11共44个联动编号全部存在于真实目录；H12无联动（原文即无），保持null。
- 6张背景图与品牌/AF-001/BG-A01资料已由交接目录提供（48条哈希已核）；本目录 approved_backgrounds_6.json 仍记 files_verified=false，需据登记表P05更新。
- 仍缺：P07 独立CLAUDE.md、P04 逐轮访谈原件。P08 Skills 396条未实测。
- v2.1 §42起的制作阶段（参考搜集、Skills核验、渲染、审核页）均未开始。

## 本会话新增 (2026-12-08 傍晚)
- approved_backgrounds_6.json：6张PNG已核字节/SHA-256（与登记表一致），原生941x1672，低于1080x1920；仍为方向通过，非Final。
- data/scoring_rules.json、compatibility_rules.json（标assumption者为工程假设）、schemas/scene_plan_template.json、usage_history_record.json
- select_scene.py：加兼容性检查、评分函数、历史state=Planned；tests 通过。
- review/index.html：本地审核页（离线，双击打开，92项+12组合+6背景）。reference/Reference_Register.csv：版权登记表头，尚无条目。
- 未做：Skills实测(无权限读.claude/skills)、参考素材实际搜集、遮罩/图层、渲染、AF-001融合。

## 参考素材与遮罩 (2026-12-08 夜)
- reference/Reference_Register.csv：11条，全部 inspiration_only，未下载任何素材；仅 REF-0010 页面明示 Unsplash License，其余许可证未核实或待核实。覆盖范围很窄（居家工作室、太空观测室、AI控制台界面、雨夜窗景），92项远未覆盖。
- masks/trial/：Y06 左右屏幕遮罩（手工目测四边形，已用叠加图人工核对贴合），状态 trial、未验收。Y01、N01–N04 未做；椅背遮挡层、桌面与机箱反射层未做。
- Y06 原图屏幕内容是画面自带的示意界面，不是真实录屏；后续替换屏幕动态时按“示意/虚构UI”记录。

## 补充 (2026-12-08 21:40)
- masks/trial/：Y01、N01–N04 的左右屏幕遮罩已生成并经叠加图目测（_all5_overlay_check_trial.png）。均为手工四边形，trial，未验收。N01–N04 右屏右下角被椅背头枕部分遮挡，遮罩未扣除该遮挡，需要补椅背遮挡层才能用于合成。
- Reference_Register.csv 共22条，新增 A02/A03/A11/B08/H03/H06 方向，全部 inspiration_only，未下载。
