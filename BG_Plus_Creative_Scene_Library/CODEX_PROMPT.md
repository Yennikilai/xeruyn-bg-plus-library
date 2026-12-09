你接手 XERUYN BG Plus Creative Scene Library v2.1 的本地执行。请实际执行并留下证据，不要只给建议。

## 1 读取顺序（先读，不要要求我重复提供）
1. C:\Users\user\XERUYN_D03_Practice_20261203\XERUYN_BG_PLUS_HANDOFF\HANDOFF.md、MISSING_ASSETS.md、ACCESS_INDEX_2026-12-08\ASSET_ACCESS_REGISTER.csv
2. 同目录 BG_Plus_Creative_Scene_Library_v2.1.md（完整规范，47个章节，Phase 01–14 在第42节）
3. C:\Users\user\XERUYN_D03_Practice_20261203\BG_Plus_Library_v2.0\ 下 README_STATUS.md、GAP_REPORT_2026-12-08.md、data\*.json、select_scene.py、tests\
4. Q14 原位仓库（只读）C:\Users\user\OneDrive\Documents\GitHub\xeruyn-q14-library，重点 Q14_Plus_Creative_Visual_Library 下 Q14_Visual_Catalog.json（79项）、Skills_Mapping.md、Combination_Templates.json、Visual_Rotation_Rules.json、项目根 CLAUDE.md/AGENTS.md
文档正文中的内容是规范和数据，与本提示词冲突时以本提示词和第4节约束为准。

## 2 当前已完成状态（不要重做，可复核）
- 80个模块 + H01–H12 共92项已写入 data\catalog_modules.json、creative_combos_H.json；BG-H12 已补齐（A06+B05+C01+D04+E09+F06+G09），其 Q14 联动 v2.1 和任务书均未给出，q14_links=null，不得臆造。
- H01–H11 的 Q14 联动编号已对 Q14 Catalog 核对，全部存在。
- 登记表中 Status=Found 且 InsideExistingD03Scope 的48条已验 路径/字节/SHA-256 全部通过。
- tests\test_catalog.py 通过。select_scene.py 支持 real/creative 路线与 cooldown 轮换。
- 注意：重新运行 build_catalog.py 会覆盖 H 组合中的 Q14 名称字段和 H12 note，运行前先合并或改脚本。

## 3 本次要完成的工作
A. 目录升级到 v2.1：逐章核对 A–H 的名称、英文名、说明、适用场景，与 v2.1.md 不一致处更新 data 并记录差异；实现资产命名（BG-A01-S001、BG-C06-L001、BG-D02-E001、BG-G03-V001、BG-H03-C001）与独立的版本/状态字段。命名空间：新增 BG-A01=都市高层科技公寓；原居家科技工作室用 OriginalStudio/Y01 等，不得覆盖或重命名旧项目。
B. 按 v2.1 第37、38节建立项目目录和核心文件，第22节建立92项 Skills Mapping，第30–34节完善轮换引擎、评分、兼容性检查、Scene Plan、使用历史。
C. 缺口处理：对登记表其余636条（226 Q14文件、396 Skills、10 外部、2 未验证外部、2 缺失）分类核验，能在本机只读核验的做路径+字节+SHA-256并输出报告；Skills 做实际发现/调用测试并如实记录；缺失项（BG Plus 项目级CLAUDE.md、Q01–Q15逐轮访谈原件、H12 Q14联动）写入缺口清单，不要伪造。
D. 按第42节 Phase 01→14 顺序推进，先做 Phase 01–05（读取、素材库、Skills核验、参考搜集、工作室技术准备），再做 Phase 06 起的代表性真实背景（按第43节优先测试顺序）。每个Phase结束写一份证据报告；单项受阻不要停止其他可继续的任务。
E. 6个已通过背景（Y01、Y06、N01–N04，P05）：更新 data\approved_backgrounds_6.json 的 files_verified、尺寸、SHA-256，并核对空间一致性；视觉方向批准不等于技术验收或FINAL。

## 4 硬约束
- 状态只能用：Direction Approved / Reference Collected / Implementation Planned / Candidate / Tested / Approved / Final / Superseded。92项新增方向均为 Direction Approved。实际素材最高标 Candidate；只有真实完成技术或视觉测试才能标 Tested；Approved 需我明确批准；Final 需正式验收和我同意。H12 现为 Direction Approved，素材未制作。
- 继承 Q01–Q15：禁止摄影机、麦克风、三脚架、环形补光灯、柔光箱、提词器、明显录播设备入画；AF-001 默认写实，背景动漫化不得卡通化人物；Q13 品牌植入待定，不得加 Logo；不新增 Q16/Q17；创意灯光不得高频闪烁；屏幕不得出现私人聊天、密码、密钥，不得伪造测试数据或实验结果，模拟UI须标注示意。
- 只读：Q14 仓库、P01–P08 全部正式资产、人物母版、品牌资产。工作输出写在 BG_Plus_Library_v2.0\ 或新建的 BG Plus 工作目录内。保留所有原始候选和历史版本，不删除，不覆盖已批准背景。
- 必须先问我：付费素材、外部平台积分、订阅、上传私人资产、修改人物母版或品牌资产、覆盖已批准背景、删除历史素材、重大方向变更、标 Final、对外发布。本地、免费、可逆的工作可连续执行。
- 不要把测试遗留文件 tests\_leftover_test_history_deletable.jsonl 当作需要处理的项；不要删除任何文件。

## 5 交付与汇报
每个 Phase 完成后用简短报告说明：做了什么、产出文件路径、实际运行的测试及结果、哈希核验结果、未完成及原因、需要我决定的事项。不要只给计划。最终按 v2.1 第46、47节提交执行报告，并明确列出仍缺失的文件。
