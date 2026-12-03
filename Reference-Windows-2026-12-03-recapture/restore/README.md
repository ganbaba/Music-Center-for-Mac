# Windows 恢复流程重采 · 2026-12-03

[原图图集](index.html) · [逐图来源及哈希](capture-index.json) · [校验和](CHECKSUMS.sha256)

本轮完成用户指定的恢复流程三种状态重采，保存 **13 张原始 JPEG，全部 2732×1536**。核心参考为：

| 状态 | 原图 | 实际结果 |
| --- | --- | --- |
| 运行时写入失败 | [05](capture/05-runtime-write-failed.jpg) | 点击开始后弹出“无法写入恢复目的地。无法恢复数据。请指定其他文件夹。” |
| 正在恢复 | [10](capture/10-restore-progress.jpg) | 真实恢复中的进度页，带停止按钮；本次抓取时数字已到100%，进度条仍在动画中，尚未进入完成页。 |
| 恢复完成 | [11](capture/11-restore-completed.jpg) | 实际显示“恢复已完成。” |

旧的[三张局部参考](../../Reference-Windows-2026-11-26-restore/README.md)完整保留。新原图直接保存 Computer Use 返回的 JPEG 字节，没有后期裁切、缩放、补画或重压缩。操作时查看的缩小预览另存临时目录，没有替换原图。

## 实际执行与数据保护

1. 在 Windows `Documents/MusicCenterRestoreRecapture-20261203` 建立全新 `backups` 和 `runtime-target` 目录；脚本遇到已有路径会拒绝覆盖。
2. 使用 Windows Music Center 原生“数据备份”向导，为当前曲库创建 `backups/current-state`，实际显示备份完成。没有使用11月26日的旧baseline覆盖当前数据。[00](capture/00-backup-ready.jpg)、[01](capture/01-backup-completed.jpg)记录备份准备和完成。
3. 使用这份新备份选择独立 `runtime-target`，通过源和目标检查，进入最终就绪页后，才在目标中创建零字节 `Music Center` 文件。[02](capture/02-runtime-source-target.jpg)、[03](capture/03-runtime-ready.jpg)、[04](capture/04-runtime-obstacle-evidence.jpg)记录过程。点击开始后出现实际运行时错误[05](capture/05-runtime-write-failed.jpg)；这不是源选择或路径预检报错。确认错误后返回曲库。
4. 随后选择同一份新备份，准备恢复到原地址；本轮在点击开始前遭模型额度中断。[06](capture/06-original-source-target.jpg)已保存。12月3日续接时，Windows App连接中心重新连接；第一次停在配置阶段，取消后重试成功。远端已重新登录，旧向导不在，重新启动Music Center后继续。
5. 只读确认备份元数据、数据目录仍存在，Music Center窗口实际为96 DPI。[07](capture/07-resume-backup-and-dpi.jpg)保留结果。初次DPI查询把多个进程的句柄数组传入函数而失败，改为逐个查询有窗口的进程后获得96；未把首次查询称为通过。
6. 恢复前完整“歌曲”列表为6首，包含两首先前的ATRAC转换样例及原有四首歌曲，[08](capture/08-library-before.jpg)。重新选择新备份，恢复到原地址，经就绪页[09](capture/09-original-ready.jpg)点击开始，捕获真实进度[10](capture/10-restore-progress.jpg)和完成[11](capture/11-restore-completed.jpg)。确认后完整歌曲列表仍为相同6首，[12](capture/12-library-after.jpg)。

备份元数据显示总计21项、172346215字节，其中音频根6项。此次没有额外做全音频逐字节比对、播放验收或Mac功能回归，不据此声称这些测试通过。Windows备份、曲库、音频和凭据均不提交。独立测试目录及新备份保留在Windows上。

## 显示校准与验收

- 沿用[已验证的显示配置](../atrac-move/calibration.json)：远程桌面1366×736，关闭Retina优化及动态会话分辨率，Music Center 96 DPI；Mac窗口截图包含标题栏，为2732×1536。
- 每张原图保存前解析JPEG尺寸，尺寸不符即拒绝保存；索引保存字节数、SHA-256与实际UTC采集时间。UTC日期12月2日17时对应香港12月3日凌晨。
- 完成后通过原生窗口菜单“移动与调整大小→右下”恢复小窗口，实测操作截图1816×1042；该操作画面不计入正式图集。
- 运行 `python3 validate.py`，只读检查13张原图的JPEG格式、尺寸、字节数、SHA-256、核心状态文件及图集链接。

本次仅更新Windows参考资料，没有改Mac源码，也没有重新构建Mac程序。后续已补齐[Windows备份与恢复停止确认及实际结果](../backup-restore-stop/README.md)。Mac归档层级已在后续代码快照对齐；Mac恢复安全停止和ATRAC停止/失败/部分成功参考仍待完成。
