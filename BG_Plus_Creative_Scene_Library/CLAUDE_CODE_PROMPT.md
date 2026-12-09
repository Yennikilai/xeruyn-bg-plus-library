# 交给 Claude Code 的启动提示词（XERUYN BG Plus v2.1）

在 Claude Code 里，工作目录选 `C:\Users\user\XERUYN_D03_Practice_20261203`（并另外授权 Q14 仓库只读：`C:\Users\user\OneDrive\Documents\GitHub\xeruyn-q14-library`），然后粘贴下面整段：

---
你现在接手 XERUYN BG Plus Creative Scene Library 的实际执行。请全程用中文汇报，不要只回复计划。

【唯一执行基准】
XERUYN_BG_PLUS_HANDOFF/BG_Plus_Creative_Scene_Library_v2.1.md。先读它的 §01–§05 与 §42–§48，其余章节按阶段需要读取。

【先读这些】
1. XERUYN_BG_PLUS_HANDOFF/HANDOFF.md、MISSING_ASSETS.md、ACCESS_INDEX_2026-12-08/ASSET_ACCESS_REGISTER.csv（684行；先看 Asset_ID、Handoff_Relative_Path、Bytes、SHA256、Claude_Access、Status 列）。
2. BG_Plus_Library_v2.0/README_STATUS.md 与 data/*.json：这是已有的数据层（A12 B10 C12 D12 E10 F10 G14 共80模块 + H01–H12 共12组合 = 92项）、select_scene.py 轮换选择器、tests/test_catalog.py（已通过）。在此基础上升级为 v2.1，不要推倒重来；新建目录名用 BG_Plus_Library_v2.1 或在原目录内版本化，保留 v2.0 历史。
3. Q14 仓库（只读）：Q14_Plus_Creative_Visual_Library/Q14_Visual_Catalog.json 共79项（T19/D18/L21/M21）。编号不连续，引用前必须在该 Catalog 里校验。不要重复整理 Q14，不复制其组件，不新建 Q14 联动数据库，只按资产 ID 引用（v2.1 §35）。

【已核实的事实，不用重做】
- 登记表中 Status=Found 且在 D03 范围内的48条副本，字节数与 SHA-256 已与登记表逐条一致。
- H01–H11 的44个 Q14 联动编号全部存在于真实 Catalog。BG-H12 的 Q14 联动原文即未给出，保持 null，不要臆造；如需建议，只作为“建议待用户确认”单列。
- BG-H12 模块：A06+B05+C01+D04+E09+F06+G09，状态 Direction Approved，素材未制作。
- 已知缺失：P07 BG Plus 独立项目级 CLAUDE.md（需你按 v2.1 新建，Q14 的 CLAUDE.md 只作参考，不能覆盖）；P04 逐轮访谈原始附件（用 P04/XERUYN_批准交接记录_v1.0.md 代替，Q13 保持待定）。
- 登记表 P08（396条）Skills 状态为 SkillDiscoveryUnverified：必须在本会话实测哪些 Skill 能被发现和调用，再据实建立 92 项 Skills Mapping，不得假定可用。

【按 §42 阶段执行，当前从 Phase 03 起】
Phase 03 Skills 核验与92项技术映射 → Phase 04 参考素材搜集与版权登记 → Phase 05 核验 Y01/Y06/N01–N04（P05 的六张 PNG）、做显示器遮罩/图层/座椅遮挡 → Phase 06 先做第一批真实背景（Y01、Y06、N01–N04、A01、A02、A03、A06）→ Phase 07 灯光/环境/屏幕模块 → Phase 08 第二批创意背景（H03、H05、H06、H08、H09、H11）→ Phase 09 AF-001 融合测试 → Phase 10 轮换机制与使用历史 → Phase 11 1080p/4K 渲染测试 → Phase 12 本地审核页 → Phase 13 接入现有工作流 → Phase 14 归档。第三批（H01、H02、H10、H12）最后做。

【权限边界（v2.1 §45）】
可自主连续执行：本地读取、免费公开参考研究、已安装 Skills 检查、本地开发、非破坏性素材处理、原创制作、免费本地动画、合成渲染、版本管理。
必须先问我：付费素材、外部平台积分、订阅、上传私人资产到第三方、修改 AF-001 正式母版、修改正式品牌资产、覆盖已批准背景、删除历史素材、重大设计方向变更、标记 Final、对外发布。
单个任务被卡住时，继续做其他能做的，不要整体停下。

【硬性规则】
- 继承 Q01–Q15，不重新访谈，不新增 Q16/Q17；Q13 品牌植入保持待定，不加 Logo/图腾。
- 禁止摄影机、麦克风、三脚架、环形补光灯、柔光箱、提词器等入画。
- 背景风格可变，AF-001 默认保持写实，不得卡通化。
- 屏幕优先真实录屏；模拟 UI 须标注为示意；不得显示私人聊天、密码、密钥；测试数据不得伪造。
- 创意灯光不得高频闪烁。F06/F07/F10 等概念硬件不得冒充真实产品。
- 状态只能如实标注：Direction Approved / Candidate / Tested 等。没有实际文件和可核验测试，不得写 已下载、已安装、已制作、已渲染、已测试、已批准、Final。提示词、方案或静态参考图不得冒充动态背景成品。
- 保留全部原始候选与历史版本；每个新文件记录路径、版本、字节数、SHA-256。
- Windows 删除受限：不要依赖删除；需要清理的文件列清单给我。

【汇报格式（§47）每阶段】
实际创建的文件与路径、参考素材数量、已核验工具、实际制作的背景/动画、测试结果与分辨率、当前阻碍、下一阶段任务、需要我批准的事项。
---
