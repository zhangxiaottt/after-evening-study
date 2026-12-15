# 制作说明

当前网页由根目录的 `build.py` 构建。这里保留了从几何建模到成片的脚本，方便继续调整，也保留了制作过程中的早期工具。

## 重新生成模型

在仓库根目录执行以下命令，使用 Blender 5.3.1 和独立的空场景。

```sh
blender --factory-startup -b --python-exit-code 1 -P production/campus.py
```

`campus.py` 使用固定随机种子，调用 `room.py`、`original_wing.py`、`dining.py` 和 `finish.py`。教室几何数据在 `corridor.json`，纹理来自 `../src/assets/`。运行后生成 `production/refined.blend` 和 `production/model.gz`，原有同名输出会被替换。先检查工程，再把需要的模型复制到 `src/model.gz`，运行 `python build.py` 更新网页。建模脚本和网页共用的几何数据在建模时导出。

## 镜头和测试

从仓库根目录开始执行。测试使用 Node.js、Playwright Core 和 Chromium。

```sh
cd production
npm ci
node node_modules/playwright-core/cli.js install chromium --only-shell
node check.cjs
```

测试会检查电脑和手机布局、七个视点、门扇点击、行走、变焦、返回、重播和素材筛选。也可以用 `node check.cjs https://zhangxiaottt.github.io/after-evening-study/` 测试在线页面。

在 `production` 目录运行 `node film.cjs` 可从网页逐帧导出 1920 × 1080 的 JPEG，已有帧会跳过。重做镜头时请先另存旧的 `frames41`。也可以下载 [五个原始帧包](https://github.com/zhangxiaottt/after-evening-study/releases/tag/production-2024)，解压到同一个 `production/frames41/`，然后执行以下命令生成无声短片 `回望.mp4`。

```sh
blender --factory-startup -b --python-exit-code 1 -P encode.py
```

## 历史脚本

`corridor.cjs` 用于提取朋友原型中的几何信息，当前工程已保留提取结果。原始 HTML 不在仓库中。早期的 `package.py`、`join.py`、`refine.py`、`webrefine.py`、`tour_update.py`、`replay.py` 和旧版测试、渲染脚本依赖特定的历史文件及相机名称。需要复查时，请在独立副本中配合 `studio.zip` 使用。部分贴图工具需要 Pillow 和本机中文字体。
