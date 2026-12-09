# XERUYN BG Plus 场景素材库 — 项目说明

主目录 `BG_Plus_Creative_Scene_Library/`。执行基准 `BG_Plus_Creative_Scene_Library_v2.1.md`。

## 每个视频制作任务

1. 先读 v2.1 规范相关章节和 `HANDOFF_2026-12-09.md`。
2. 在主目录运行 `python select_scene_v21.py --track real|creative [--topic ...] [--time day|night]` 取场景与 Q14 编号，当作起点按内容调整。
3. 先把方案给用户看，再制作。
4. 新成品放 `produced/`，运行 `python tools/build_v21.py` 登记，再运行 `python tests/test_v21.py`。

Q14 是独立仓库 `xeruyn-q14-library`，只按编号引用，不复制其内容。

## 规则

- 必须先征求批准：付费素材、积分消耗、向第三方上传私人资产、修改人物或品牌正式资产、删除历史文件、重大视觉方向变更、Final 封版。
- 不编造下载、安装、测试、渲染结果。版本一律 `_v###` 递增，不覆盖。Approved / Final 只能由用户标记。
- AF-001 不换脸、不重绘、不美颜、不改母图。人物素材与品牌档案不放进本仓库。
- Q13 品牌植入待定。画面中不出现摄影机、麦克风等录播设备。
- 示意界面与示例数据不得当作真实结果。
