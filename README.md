# 晚自习以后

**培优部 · 2024 届**　｜　[进入游戏](https://zhangxiaottt.github.io/after-evening-study/game/)　·　[步行漫游](https://zhangxiaottt.github.io/after-evening-study/campus/#walk)　·　[全校总览](https://zhangxiaottt.github.io/after-evening-study/campus/)　·　[夜间漫游](https://zhangxiaottt.github.io/after-evening-study/)　·　[影像素材库](https://zhangxiaottt.github.io/after-evening-study/media/)　·　[下载 Blender 工程](https://github.com/zhangxiaottt/after-evening-study/raw/refs/heads/main/blender/campus.blend)　·　[制作档案](https://github.com/zhangxiaottt/after-evening-study/releases/tag/production-2024)

晚自习结束了。从 41 班门口回头，还能看见 42 班和 43 班的牌子。矮墙边的书箱排到檐廊尽头，背着书包的人已经走到路灯下。再往前，食堂上方亮着一行红字。

> 前路漫漫亦灿灿

[![从檐廊回望教室](media/photos/hallway.png)](https://zhangxiaottt.github.io/after-evening-study/)

这段夜景取材于一次真实的放学录像和朋友制作的《放学以后》。我们参考原作还原了班牌、教室、书箱和走廊的交互，用 Blender 搭建夜景，再用 Three.js 让这条路可以自由走动。录像里看不清的地方，根据记忆补全。

## 散场之前 · 校园开放世界单人游戏

[![晚霞里的北门，点击开始游戏](game/cover.jpg)](https://zhangxiaottt.github.io/after-evening-study/game/)

[从南区檐廊出发](https://zhangxiaottt.github.io/after-evening-study/game/)。毕业册里少了三张留言页，班长约你在食堂的红字底下碰头。找回留言，去北门回望校园，给毕业册拍一张封底。故事和对白是为游戏创作的，校舍沿用现有的校园模型，部分楼位和尺寸仍待校对。

可以随时离开主线，骑车去操场挑战 12 道标记，找齐 8 张明信片，或点附近的同学聊两句。从傍晚到夜里，教室的灯会陆续亮起来。完成主线后，仍可自由探索。

| 操作 | 电脑 | 手机 |
| --- | --- | --- |
| 行走、环顾 | WASD 或方向键移动，Shift 加速，拖动画面环顾，V 切换视角 | 左下摇杆、拖动画面、右下视角按钮 |
| 接任务、拾取 | 靠近后按 E，点附近的同学可交谈 | 点黄色互动按钮或附近的同学 |
| 骑行 | B 上下车，W 加速，S 刹车或倒车，A/D 转向 | 点骑车或下车，前后推摇杆控制车速，左右转向 |
| 寻路 | 点任务卡或路面，按 M 打开地图选点，空格停下 | 点任务卡、路面或小地图，推动摇杆接手 |
| 拍照、收藏、暂停 | P 随手拍，J 查看明信片，Esc 暂停 | 在暂停菜单里拍照，点右上角的明信片或暂停按钮 |

**存档**　浏览器在本机保存故事进度、位置、明信片和单圈纪录。没有云同步，清除站点数据会丢失存档。挑战途中退出后需重新开始该圈。照片可以另存为 JPG。离线游玩可下载 [game/index.html](https://github.com/zhangxiaottt/after-evening-study/raw/refs/heads/main/game/index.html)，离线与线上存档相互独立。

**旧版**　[游戏开发前的完整项目](https://github.com/zhangxiaottt/after-evening-study/tree/campus-walk-v1) 已单独保留，原有的步行和夜间漫游仍可直接打开。

## 白天再走一遍

[背上书包，走进校园](https://zhangxiaottt.github.io/after-evening-study/campus/#walk)。从南区的檐廊出发，可以跟着同学穿过连廊，绕到食堂，或去操场跑一圈。在总览里选中一栋楼再点「步行漫游」，可以从楼旁出发。

| 操作 | 电脑 | 手机 |
| --- | --- | --- |
| 走动、跑步 | WASD 或方向键，按住 Shift 跑步 | 左下摇杆，轻点「跑步」切换 |
| 环顾、切换视角 | 拖动画面，V 切换第一或第三人称 | 拖动画面，点右上角视角按钮 |
| 自动行走 | 点击路面，或按 M 在地图上选目的地 | 点路面或小地图 |
| 停下 | 空格或方向键接手 | 点「自动行走」或推动摇杆 |
| 返回 | Esc 依次关闭地图、停止自动行走、退出步行 | 点「返回总览」 |

地图下方可直达北门、檐廊、食堂和操场。步行范围主要是室外和开放的檐廊，想进 41 班请切到夜间漫游。

[![北门与教学楼](campus/entrance.png)](https://zhangxiaottt.github.io/after-evening-study/campus/#entry)

[北门](https://zhangxiaottt.github.io/after-evening-study/campus/#entry) · [檐廊](https://zhangxiaottt.github.io/after-evening-study/campus/#hall) · [操场](https://zhangxiaottt.github.io/after-evening-study/campus/#pitch) · [食堂](https://zhangxiaottt.github.io/after-evening-study/campus/#dining)

从 [全校三维总览](https://zhangxiaottt.github.io/after-evening-study/campus/) 选择「总平面」和「编号」，点选建筑即可查看暂定楼名和楼层。拖动旋转，右键平移，滚轮缩放。手机可以双指缩放。欢迎用编号告诉我们哪一栋还需要调整。

[鸟瞰图](campus/aerial.png) · [总平面图](campus/plan.png) · [全校 Blender 工程](blender/campus-wide.blend) · [楼栋表与参考资料](production/campus-wide/README.md)

全校模型参考校园报道、俯视影像和原有夜景，42 个编号用于编辑。部分楼栋功能和层数待确认，食堂暂放在 S10。41 班的晚自习场景仍可从夜间漫游进入。

## 怎么走

打开 [在线漫游](https://zhangxiaottt.github.io/after-evening-study/) 就能从走廊出发。想先看一遍短片，点右上角的 **▷ 重走一遍**。镜头会从 41 班门口回望，转身经过书箱，走到路灯下。全程约 17 秒，随时可以拖动画面接手。

| 想做什么 | 操作 |
| --- | --- |
| 换个位置 | 底部依次是走廊起点、43 班、42 班、41 班、连廊、办公室外廊和教室内。右上角可直达灯下和食堂 |
| 行走与环顾 | WASD 或方向键行走，按住 Shift 加速。拖动环顾，滚轮变焦。触屏用左下角方向键走动 |
| 打开 41 班的门 | 到门口点门扇、右上角按钮或按 E。选择「教室内」可从后排看讲台 |
| 离开固定视点 | 连廊、办公室外廊和教室内可以环顾。按 Esc 从教室返回门口，其他位置返回走廊 |
| 暂停或拍照 | 空格暂停或继续，太阳按钮切换亮度，H 隐藏或恢复界面。触屏隐藏后轻点画面恢复 |

[![灯下](media/photos/courtyard.png)](media/photos/courtyard.png)

## 素材上传

[上传照片](https://github.com/zhangxiaottt/after-evening-study/upload/main/media/photos)　·　[上传视频](https://github.com/zhangxiaottt/after-evening-study/upload/main/media/videos)　·　[浏览全部素材](https://zhangxiaottt.github.io/after-evening-study/media/)

1. 有写入权限的朋友可以直接上传。其他人欢迎 [Fork](https://github.com/zhangxiaottt/after-evening-study/fork)，把文件放进相应目录，再发起 Pull Request。
2. 照片放在 `media/photos/`，支持 JPG、PNG、WebP、AVIF 和 GIF。视频放在 `media/videos/`，推荐使用 H.264 编码的 MP4，也会列出 WebM、MOV 和 M4V。部分浏览器需要下载后播放。
3. 文件名会成为标题，例如 `2024-06-05-走廊尽头.jpg`。请用不同的名字保留每段回忆。合入 `main` 后，GitHub Pages 在构建时更新目录，无需编辑网页。大视频可以先压缩，或用 Git 提交。
4. 仓库和历史记录公开可见。请只上传有权公开的内容，先征得出镜者同意，移除定位、姓名、学号和其他个人信息。当前素材库收录了三张场景渲染和一段生成的漫游短片，原始实拍录像保留在本地。

## 本地运行和修改

直接下载 [单文件漫游](https://github.com/zhangxiaottt/after-evening-study/raw/refs/heads/main/index.html)，用支持 WebGL 2 和 DecompressionStream 的现代浏览器打开。模型、贴图和 Three.js 都已内嵌。完整素材库请访问线上页面。

```sh
git clone https://github.com/zhangxiaottt/after-evening-study.git
cd after-evening-study
python build.py
```

- **网页**　修改 [src/scene.html](src/scene.html)，再用 Python 3 运行 `build.py` 重新生成 `index.html`。构建只用标准库。提交时一起提交模板与生成文件。
- **游戏与全校漫游**　运行 `python production/campus-wide/build.py` 同时生成 `game/index.html` 和 `campus/index.html`。详见 [校园制作说明](production/campus-wide/README.md)。
- **场景**　[blender/campus.blend](blender/campus.blend) 已打包贴图，制作版本为 Blender 5.3.1。网页读取 [src/model.gz](src/model.gz) 和 [src/assets](src/assets)。在 Blender 中手动修改工程后，网页不会自动同步。
- **制作过程**　[production](production/) 保存了建模、教室几何数据、材质、镜头、编码和测试脚本。详见 [制作说明](production/README.md)。
- **部署**　Fork 后在 Settings → Pages 选择从 `main` 分支根目录发布。保留 Jekyll 构建，让 [media/catalog.json](media/catalog.json) 自动收集素材路径。独立维护时请将 README 和素材页里的仓库地址改成自己的。
- **旧版本**　[制作档案](https://github.com/zhangxiaottt/after-evening-study/releases/tag/production-2024) 的 `studio.zip` 收录初版、10 秒与 48 秒镜头版本、阶段工程、试渲染及本次交互调整前的漫游。另有五个独立压缩包，保存《回望》的全部 417 帧。下载仓库源码时需另行下载这些附件。

## 致谢与使用

感谢朋友制作的《放学以后》教学楼漫游原型，也感谢每位愿意补上这段记忆的同学。欢迎访问、Fork 和提交改动。请保留原作者署名，转载或另行使用影像、模型与原型素材前请取得相应作者许可。Three.js 遵循其 [MIT 许可](src/THREE-LICENSE.txt)。
