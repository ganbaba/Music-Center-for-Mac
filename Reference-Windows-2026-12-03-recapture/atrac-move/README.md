# Windows ATRAC 原文件移动重采 · 2026-12-03

[原图图集](index.html) · [逐图来源及哈希](capture-index.json) · [校准配置](calibration.json) · [校验和](CHECKSUMS.sha256)

本轮按用户确认的 **2732×1536** 标准重新执行独立 ATRAC 转换/移动，保存 **16 张正式原始 JPEG**。所有正式图保存前校验真实像素尺寸，逐字节保存Computer Use返回的JPEG，未后期缩放、裁切、补画或重压缩。原有248张标准参考、12月2日9张小窗口运行证据及其他既有文件全部保留。

## 校准结果与可复用操作

- Windows App Lucas连接设置：自定义远程画布 **1366×736**、32位颜色；全屏启动、所有监视器、Retina优化和动态会话分辨率关闭。只断开和重连显示，未注销Windows。
- 使用原生“缩放窗口”后，Mac窗口逻辑尺寸1366×768；包括32点标题栏，实际Computer Use原图 **2732×1536**。远端PowerShell只读确认Windows桌面1366×736，GetDpiForWindow确认Music Center实际 **96 DPI**。
- 与旧ATRAC介绍页对照，主要面板宽度和控件布局比例一致；环境背景、时间和字体栅格化并未作整图逐像素相等判定。
- 小窗口操作已验证：在原生“窗口”菜单启用“适应窗口大小”，双击标题栏切换原生窗口缩放。实测可在 **1736×1000操作截图**与 **2732×1536采集截图**之间切换，远端画布保持不变。本轮结束已恢复小窗口。操作模式截图仅留本地临时目录，不混入正式图集。
- 重连后应重新核对“连接→键盘模式→Unicode”。本轮曾因输入解析错误失败一次，记录保存在[单独的失败索引](attempts-index.json)，未计入16张正式参考，也不是ATRAC运行失败证据。该次脚本在解析阶段失败；随后只读确认新测试目录仍不存在，再执行分段准备。

## 本次真实执行

1. 在保留下载源和之前测试目录的前提下，新建Windows独立目录 `Documents/MusicCenterUICapture-20261203-recapture`，只复制 `Downloads/at3p_sample1.oma` 到 `move-source/atrac-move.oma`，671184字节。准备脚本拒绝覆盖已存在测试目录。
2. 原版实际导入完成、扫描找到样例，选择FLAC和“移动至指定文件夹”，指向本轮 `moved-originals`。完整选项页无需滚动；记录磁盘准备页后点击开始。
3. 实际捕获“正在转换文件”进度页和“文件转换完成”，随后通过文件选择器只读核对目录，没有再次导入查看到的文件。
4. 源目录只剩 `atrac-move.flac`；原OMA位于 `moved-originals/Unknown Artist/Unknown Album/atrac-move.oma`。源位置 `SOURCE_OMA_EXISTS=False`。
5. 移动后OMA与保留下载源SHA-256均为 `3B65C6354FA99DF436CCD43629FAF89F031BDBE516B3DA6749A600193855D4D3`；FLAC实际1878958字节。

本轮只验证输出存在/大小及原OMA移动后内容完整，未追加播放或PCM等价测试。核验脚本：[采集前只读核验](verification-before.ps1)、[独立副本准备](setup.ps1)、[采集后只读核验](verification-after.ps1)、[窗口DPI只读核验](verification-display.ps1)。EncodedCommand只为避免远程键盘丢失符号，提交的是可审阅的原始脚本文本。音频、曲库数据库、完整备份、凭据和构建产物均不提交。

## 旧图对应及剩余事项

12月2日移动选项、准备、进度、完成、源目录、艺术家/专辑目标目录、移动后OMA及哈希的9项证据均有本轮标准尺寸对应；本轮另补校准、导入和空目标证据。[旧证据](../../Reference-Windows-2026-12-02-special/atrac-move/README.md)保持不变。

后续已完成[恢复流程3种状态的2732×1536重采](../restore/README.md)，旧局部图保留。停止、实际转换失败、部分成功等缺失状态仍待补采；Mac原文件归档目录层级差异也尚未修改。本轮没有Mac源码改动，不将本次参考重采称为第四项全部完成。

## 验证

运行 `python3 validate.py`，复核全部正式图和失败记录的JPEG编码、2732×1536尺寸、SHA-256及图集链接。该脚本只读。此次仅新增参考资料，未重新构建Mac程序。
