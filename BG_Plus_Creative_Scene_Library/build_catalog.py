import json,os
here=os.path.dirname(os.path.abspath(__file__))
def mods(pref,items,creative_from=None,real=None):
    out=[]
    for i,(zh,en) in enumerate(items,1):
        out.append({"id":f"BG-{pref}{i:02d}","zh":zh,"en":en,"track":("creative" if creative_from and i>=creative_from else "real") if creative_from else "both","status":"design_approved_direction","asset_file":None})
    return out
A=[("都市高层科技公寓","Urban High-Rise Technology Apartment"),("私人 AI 研究室","Private AI Research Lab"),("智慧科技书房","Intelligent Technology Library"),("科技创客实验工坊","Technology Maker Workshop"),("Loft 创意科技工作室","Creative Technology Loft"),("自然生态科技空间","Biophilic Technology Workspace"),("智能生活客厅","Smart Living Room"),("科技创意咖啡馆","Technology Creative Cafe"),("未来太空观测室","Futuristic Space Observation Lounge"),("地下 AI 指挥中心","Underground AI Command Center"),("电脑内部微观世界","Microscopic Computer World"),("无限数字知识空间","Infinite Digital Knowledge Space")]
B=[("自然生活纪实","Natural Documentary Realism"),("银白极简科技","Silver-White Minimal Technology"),("曜石黑高级科技","Obsidian Luxury Technology"),("复古未来主义","Retrofuturism"),("有机未来科技","Organic Futurism"),("工业硬核科技","Industrial Hard-Tech"),("混合媒介艺术空间","Mixed Media Art Environment"),("3D微缩玩具世界","3D Miniature Toy World"),("二次元科技空间","Anime Technology Environment"),("超现实科技艺术","Surreal Technology Art")]
C=[("清晨柔和日光","Soft Morning Daylight"),("明亮午间自然光","Bright Midday Natural Light"),("黄金时刻暖光","Golden Hour Lighting"),("蓝调黄昏","Blue Hour Twilight"),("雨天漫射柔光","Rainy Day Diffused Lighting"),("智慧银淡紫科技光","Silver Lavender Technology Lighting"),("青蓝暖橙电影光","Cinematic Teal and Orange Lighting"),("深红银白实验光","Crimson and Silver Laboratory Lighting"),("翡翠绿智慧光","Emerald Intelligence Lighting"),("电脑屏幕主光","Monitor-Driven Lighting"),("虹彩折射光","Iridescent Refractive Lighting"),("极光能量氛围","Aurora Energy Lighting")]
D=[("屏幕同步环境反射","Screen-Synchronized Environmental Reflections"),("窗外雨滴动态","Animated Window Raindrops"),("都市车流与城市夜景","Urban Traffic and Night Skyline"),("自然日光移动","Moving Natural Sunlight"),("真实硬件运行","Running Computer Hardware"),("桌面AI吉祥物互动","Desktop AI Mascot Interaction"),("机器人自动工作","Autonomous Robot Activity"),("环境神经光路传导","Environmental Neural Light Flow"),("日夜时间流转","Day-to-Night Environmental Transition"),("现实空间数字化","Reality-to-Digital Transformation"),("环境重力异常","Environmental Gravity Anomaly"),("环境隐藏世界揭秘","Hidden World Environmental Reveal")]
E=[("经典左右分区","Classic Left-Right Composition"),("双屏环绕人物","Dual-Monitor Surround Composition"),("斜角纵深工作区","Diagonal Depth Composition"),("全景窗景口播","Panoramic Window Talking Head"),("深纵向科技空间","Deep Technology Space"),("巨型设备陪衬","Oversized Device Composition"),("盒中科技工作室","Boxed Technology Studio"),("现实与未来双空间","Reality-Future Dual Space"),("环形沉浸工作区","Circular Immersive Workspace"),("多层空间揭幕","Layered Spatial Reveal")]
F=[("经典双屏透明主机","Classic Dual Monitors and Glass PC"),("超宽曲面工作站","Curved Ultrawide Workstation"),("横竖屏组合","Landscape and Portrait Monitor Setup"),("三屏AI研发工作站","Triple-Monitor AI Workstation"),("上下堆叠显示器","Vertically Stacked Monitors"),("透明未来显示器","Transparent Futuristic Display"),("沉浸式巨型显示墙","Immersive Display Wall"),("复古与现代电脑组合","Retro-Modern Computer Setup"),("AI算力服务器工作区","AI Computing Server Workspace"),("空间计算全息终端","Spatial Computing Holographic Terminal")]
G=[("视频剪辑时间轴","Video Editing Timeline"),("Motion Graphics制作","Motion Graphics Workspace"),("AI实时对话","Live AI Conversation"),("程序代码实时运行","Live Code and Terminal Execution"),("AI Agent自动化流程","AI Agent Automation Workflow"),("3D模型实时渲染","Real-Time 3D Rendering"),("真实实验数据看板","Real Experiment Analytics Dashboard"),("AI图像生成过程","AI Image Generation Workflow"),("神经网络数据传导","Neural Network Data Flow"),("多模型同步对比","Multi-Model Comparison"),("AI Agent任务控制台","AI Agent Mission Control Dashboard"),("游戏化科技任务界面","Gamified Technology Task Interface"),("原创动态科技艺术","Original Dynamic Technology Art"),("数字世界入口","Digital World Portal")]
cat={"A":mods("A",A,9),"B":mods("B",B),"C":mods("C",C),"D":mods("D",D,6),"E":mods("E",E),"F":mods("F",F),"G":mods("G",G)}
for m in cat["F"]:
    if m["id"] in("BG-F06","BG-F07","BG-F10"): m["concept_hardware"]=True; m["note"]="概念硬件，不得冒充真实产品"
for m in cat["G"]:
    m["screen_rule"]="优先真实录屏；模拟UI须标注为示意；不得伪造数据或显示私人信息"
for m in cat["B"]:
    m["af001_style"]="realistic_default"
H=[("H01","巨型AI工作室","Giant AI Studio","A11 B10 D12 E06 F07 G14","T07 D04 L08 M10"),
("H02","来自未来的科技博主","Technology Creator from the Future","A09 B05 C12 E04 F06 G09","T15 D21 L10 M21"),
("H03","桌面AI微型工厂","Desktop AI Miniature Factory","A04 B08 D06 D07 E07 G05","T16 D08 L07 M16"),
("H04","过去与未来两个世界","Past and Future Dual Reality","A01 B04 D10 E08 F08 G10","T21 D05 L15 M18"),
("H05","AI黑箱实验室","AI Black Box Laboratory","A10 B03 C10 D12 F09 G07","T20 D16 L02 M20"),
("H06","芯片内部口播","Inside the Microchip","A11 B10 C06 D08 E05 G09","T13 D20 L07 M10"),
("H07","AI游戏任务世界","AI Quest World","A12 B09 D10 E07 G12","T13 D17 L14 M19"),
("H08","失去重力的工作室","Zero-Gravity Studio","A05 B10 C07 D11 E09","T03 D18 L12 M15"),
("H09","真人进入漫画世界","Real Person in a Comic World","A05 B07 B09 D10 E10","T17 D09 L14 M12"),
("H10","房间背后的数字宇宙","Digital Universe Behind the Room","A12 B10 D12 E10 G14","T19 D18 L19 M20"),
("H11","雨夜科技随想","Rainy Night Technology Reflections","A01 B01 C05 D02 D03 E04 F01","T02 D05 L06 M01"),
("H12","人类与AI共生空间","Human-AI Coexistence Space","A06 B05 C01 D04 E09 F06 G09",None)]
combos=[]
for cid,zh,en,mods_,q in H:
    ids=["BG-"+x for x in mods_.split()]
    c={"id":"BG-"+cid,"zh":zh,"en":en,"modules":ids,"q14_links":q.split() if q else None,"track":"creative"}
    c["status"]="direction_approved"; c["asset_status"]="not_produced"; c["fixed_combo"]=False
    c["use_cases"]=None
    if cid=="H12":
        c["use_cases"]="人机协作、未来生活及科技哲学"; c["concept"]="自然植物与未来科技共同构成生活及工作环境"
        c["q14_links"]=None; c["q14_note"]="用户未提供H12的Q14联动，待补；不得臆造"
    combos.append(c)
inherit={"q01_q15":"见 data/studio_spec_inherited.json","hard_rules":["禁止摄影机/麦克风/三脚架/环形补光灯/柔光箱/提词器入画","AF-001默认写实，背景动漫化不得卡通化人物","Q13品牌植入待定，不得擅自加Logo","不新增Q16/Q17","视觉方向批准≠技术验收/FINAL","保留全部原始候选与历史版本","屏幕不得显示私人资料、密码、密钥；测试数据不得伪造","创意灯光不得高频闪烁"]}
approved=[{"id":i,"zh":z,"en":e,"visual_direction_approved":True,"files_verified":False,"sha256":None} for i,z,e in [("Y01","日间自然科技版","Natural Daylight Technology Studio"),("Y06","明亮银白科技版","Bright Silver-White Technology Studio"),("N01","淡紫暖光夜间版","Lavender Warm Night Studio"),("N02","明亮银白夜间版","Bright Silver-White Night Studio"),("N03","冷暖电影科技夜间版","Cinematic Cool-Warm Night Studio"),("N04","都市夜景科技版","Urban Skyline Night Studio")]]
for n,o in [("catalog_modules",cat),("creative_combos_H",combos),("hard_rules",inherit),("approved_backgrounds_6",approved)]:
    json.dump(o,open(os.path.join(here,"data",n+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in cat.items()},len(combos))
