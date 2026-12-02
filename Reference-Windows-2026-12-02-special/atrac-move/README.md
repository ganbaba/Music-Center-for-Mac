# Windows ATRAC 原文件移动实测 · 2026-12-02

[截图目录](index.html) · [逐图来源](capture-index.json) · [SHA-256](CHECKSUMS.sha256)

通过Computer Use操作Windows App的Lucas小窗口，保存9张原始1800×1080 JPEG；逐字节复制，未裁切、缩放、补画或重压缩。临时文件误用.png后缀，已按实际编码保存为.jpg，未转换图像。原图包含远程指针光晕、Mac标题栏和Windows任务栏。小窗口导致选项页滚动，不能将可视高度当成完整面板尺寸。

## 实际执行与核验

1. 原版先搜索无ATRAC。只导入独立测试副本 `Documents/MusicCenterUICapture-20261202-1846/move-source/atrac-move.oma`，亲见导入完成及搜索找到ATRAC。
2. 选择FLAC、移动至指定文件夹，目标为同一测试根目录的 `moved-originals`。点击开始，捕获真实100%转换页及“文件转换完成”。
3. 源目录只剩 `move-source/atrac-move.flac`，1,878,958字节；PowerShell实测 `SOURCE_OMA_EXISTS=False`。
4. 原OMA实际位于 `moved-originals/Unknown Artist/Unknown Album/atrac-move.oma`。这是本次缺失艺术家、专辑信息样例的真实路径，不推断其他元数据、非法字符和重名处理规则。
5. 移动后OMA与保留的 `Downloads/at3p_sample1.oma` 的SHA-256均为 `3B65C6354FA99DF436CCD43629FAF89F031BDBE516B3DA6749A600193855D4D3`，原文件内容完整。

目录内容通过“导入文件”选择器只读查看，未二次导入。随后PowerShell只读校验使用EncodedCommand避免远程输入丢失符号，没有额外写入操作。

未上传音频、数据库、完整备份、凭据或构建产物。下载原样例保留；测试FLAC和归档OMA保留在Windows独立目录。

## Mac版对照及剩余事项

当前 `Sources/ATRACConversion.swift` 的archive将OMA直接放入所选目录；原版实际建立艺术家/专辑子目录，存在行为差异，待修正并测试。本次仅新增参考，未修改或构建Mac程序。

此组只完成实际移动；停止、实际转换失败、部分成功及备份/恢复停止仍待采集。移动后哈希已核验；FLAC本轮仅验证存在和大小，未做播放或PCM等价测试。

## 保存与上传状态

本地原图及说明已保存并核验。早先自动审批服务曾返回403，失败时Git写入未执行；用户要求重试后提交成功。最终上传结果以远端提交核验及本阶段报告为准。
