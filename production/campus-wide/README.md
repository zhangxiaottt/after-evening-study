# 全校模型 · 步行漫游

[打开三维总览](https://zhangxiaottt.github.io/after-evening-study/campus/) · [查看楼栋表](buildings.csv) · [下载 Blender 工程](../../blender/campus-wide.blend)

这是一份方便校友一起校对的日间模型。请先选「总平面」和「编号」，再点击楼体，或从下拉列表选取编号后点「近看」。反馈时写清编号、哪一面、哪一层和记忆中的样子。照片可以经[素材库](https://zhangxiaottt.github.io/after-evening-study/media/)提交，上传前请先确认公开权限并移除个人信息。

## 哪些部分有依据

- 从 [Esri World Imagery](https://www.arcgis.com/home/item.html?id=10df2279f9684e4a9f6a7f08febac2a9) 目视估算了校园轮廓、操场和主要楼群的相对位置。底图年份不详。模型中的北向按道路校正，尺寸为近似值。
- 依据 [2023 年校园报道](https://www.sohu.com/a/648187781_121642625) 的北门照片、航拍和球场照片调整了弧形门廊、花坛、广场、旗台、中轴楼和教学翼。入口石墙沿用留白设计。参考了[一期建筑介绍](https://www.gx211.cn/school/schoolcontent1914.shtml)和[南北校区说明](https://wy.zzuit.edu.cn/info/1020/5256.htm)。报道与卫星底图未随仓库发布。
- 檐廊和连廊的尺度、书箱与餐厅屏幕延续夜景工程。S10 暂作餐厅展示，红字为纪念文案。培优部与 41 班在总图上的位置仍需确认。夜间漫游保持独立。
- 42 个模型编号包含门楼和附楼。部分相连建筑拆分为独立对象。编号、名称和总数均为项目内部索引。立面、层数、场地划线、树种和设施分布含推定细节，未逐栋实测。

## 步行与人流

[直接进入步行模式](https://zhangxiaottt.github.io/after-evening-study/campus/#walk)。白天的同学使用夜间漫游的四款角色模型。101 名模拟行人按各自路线移动，沿途有结伴步行和跑步的同学。人流和路线均为场景演示。按「暂停人流」可以单独探索。

- `paths.py` 从 `data.gz` 读取建筑和场地，生成每格 25 厘米的地面高度与障碍数据，从 `src/model.gz` 提取校服角色的各个关节网格。
- `walk.js` 负责角色动作、碰撞、跟随相机、地图选点和路径搜索。使用楼栋表的坐标，东向为 X 正方向，南向为 Y 正方向。改变楼栋尺寸或道路后，请复查起点和人流路线。
- 室外碰撞采用单层高度图，架空连廊下方可以通行。教学楼内部和上层楼梯尚未开放。模拟行人会尽量让开玩家，拥挤处仍可能发生穿插。

## 修改与构建

在仓库根目录运行。需要 Blender 5.3.1 和 Python 3。只更新网页交互时可以只运行第二行。

```sh
blender --factory-startup -b --python-exit-code 1 -P production/campus-wide/model.py
python production/campus-wide/build.py
```

建模脚本读取 `buildings.csv` 和项目内的 LED 贴图，写出 `blender/campus-wide.blend`、`data.gz` 和五张渲染图。表格中东距和南距以模型西北角为基准，单位为米。N、S、W 分别表示北区、南区与西南区。L 为独立连廊。移动建筑后请复核连廊和附属物对接。重建会替换同名文件，手工改动请先另存。

打包脚本从 `view.html`、`data.gz` 和项目内的 Three.js 生成 `campus/index.html`，可单独离线打开。跳转夜景需要保留仓库目录结构。网页使用预先生成的几何数据，直接编辑 Blender 文件不会同步至网页。

安装 [制作目录的测试依赖](../README.md) 后运行 `node production/campus-wide/check.cjs` 检查模型视角、手机布局和返回夜景的链接，再用 `node production/campus-wide/walk-check.cjs` 验证步行交互。

## 游戏

同一条 Python 打包命令还会生成独立的 `game/index.html`。步行和游戏共享 `walk.js` 的人物、相机、碰撞网格和寻路。仅游戏页注入 `game.html`、`game.css` 和 `game.js`，后者负责故事、骑行、计时、天空与灯光、拍照以及本地存档。修改任务点时使用以米为单位的东距、南距，并重新检查路线能否走通。

运行 `node production/campus-wide/game-check.cjs` 检查游戏。测试首先直接打开生成页面，验证骑行、对话、续玩、拍照与手机布局。随后在浏览器内存中加速模拟导航并控制自行车过弯，检查所有收集点、结局、单圈纪录与重新开局。测试辅助函数不会打包进发布页。设置环境变量 `SHOTS` 为截图目录可导出各阶段画面。
