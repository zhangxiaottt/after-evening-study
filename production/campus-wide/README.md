# 全校模型 · 校对稿 02

[打开三维总览](https://zhangxiaottt.github.io/after-evening-study/campus/) · [查看楼栋表](buildings.csv) · [下载 Blender 工程](../../blender/campus-wide.blend)

这是一份方便校友一起校对的日间模型。请先选「总平面」和「编号」，再点击楼体，或从下拉列表选取编号后点「近看」。反馈时写清编号、哪一面、哪一层和记忆中的样子。照片可以经[素材库](https://zhangxiaottt.github.io/after-evening-study/media/)提交，上传前请先确认公开权限并移除个人信息。

## 哪些部分有依据

- 从 [Esri World Imagery](https://www.arcgis.com/home/item.html?id=10df2279f9684e4a9f6a7f08febac2a9) 目视估算了校园轮廓、操场和主要楼群的相对位置。底图年份不详。模型中的北向按道路校正，尺寸为近似值。
- 依据 [2023 年校园报道](https://www.sohu.com/a/648187781_121642625) 的北门照片、航拍和球场照片调整了弧形门廊、花坛、广场、旗台、中轴楼和教学翼。入口石墙沿用留白设计。参考了[一期建筑介绍](https://www.gx211.cn/school/schoolcontent1914.shtml)和[南北校区说明](https://wy.zzuit.edu.cn/info/1020/5256.htm)。报道与卫星底图未随仓库发布。
- 檐廊和连廊的尺度、书箱与餐厅屏幕延续夜景工程。S10 暂作餐厅展示，红字为纪念文案。培优部与 41 班在总图上的位置仍需确认。夜间漫游保持独立。
- 42 个模型编号包含门楼和附楼。部分相连建筑拆分为独立对象。编号、名称和总数均为项目内部索引。立面、层数、场地划线、树种和设施分布含推定细节，未逐栋实测。

## 修改与构建

在仓库根目录运行。需要 Blender 5.3.1 和 Python 3。只更新网页交互时可以只运行第二行。

```sh
blender --factory-startup -b --python-exit-code 1 -P production/campus-wide/model.py
python production/campus-wide/build.py
```

建模脚本读取 `buildings.csv` 和项目内的 LED 贴图，写出 `blender/campus-wide.blend`、`data.gz` 和五张渲染图。表格中东距和南距以模型西北角为基准，单位为米。N、S、W 分别表示北区、南区与西南区。L 为独立连廊。移动建筑后请复核连廊和附属物对接。重建会替换同名文件，手工改动请先另存。

打包脚本从 `view.html`、`data.gz` 和项目内的 Three.js 生成 `campus/index.html`，可单独离线打开。跳转夜景需要保留仓库目录结构。网页使用预先生成的几何数据，直接编辑 Blender 文件不会同步至网页。

安装 [制作目录的测试依赖](../README.md) 后运行 `node production/campus-wide/check.cjs` 检查模型视角、手机布局和返回夜景的链接。
