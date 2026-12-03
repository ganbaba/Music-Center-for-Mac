# Windows 备份与恢复停止实测 · 2026-12-03

[原图图集](index.html) · [原图索引](capture-index.json) · [SHA-256](CHECKSUMS.sha256) · [未捕获停止的尝试](attempts.json)

本项补齐 Windows 原版**备份与恢复的停止确认、确认停止后的实际结果和磁盘状态**。保存21张原始JPEG，全部2732×1536；直接保存Computer Use返回的字节，未后期裁切、缩放、补画或重压缩。查看用的小图另存临时目录，未替换正式原图。

## 核心状态

| 流程 | 停止确认 | 确认“是”后的实际结果 | 磁盘核对 |
| --- | --- | --- | --- |
| 数据备份 | [10](capture/10-backup-stop-confirmation.jpg)：实际96%，警告“备份流程未完成。停止流程将损坏中途创建的备份数据。是否确定停止备份流程?”；“否”有默认焦点。 | [11](capture/11-backup-stopped-return-library.jpg)：直接返回原7首测试曲库，没有单独的“停止完成”页面。 | [12](capture/12-backup-stop-disk-check.jpg)：本次未完成的独立备份目录已经移除，原测试源WAV仍在。 |
| 恢复备份数据 | [15](capture/15-restore-stop-confirmation.jpg)：实际96%，警告“停止恢复操作后，临时保存的数据将使本程序恢复至开始进行恢复操作之前的状态。是否确定停止恢复操作?”；“否”有默认焦点。 | [16](capture/16-restore-stopped-return-library.jpg)：直接返回恢复前的7首测试曲库，没有单独的“停止完成”页面。 | [17](capture/17-restore-stop-disk-check.jpg)：本次独立目标中的`Music Center`输出目录已经移除，回退备份仍在。 |

这四张核心图均来自真实开始、实际点击停止和确认“是”的操作；没有把普通完成页当成停止结果，也没有强制结束进程。确认框默认“否”已从原图核对，本次未另执行“否→继续完成”的分支。

## 测试准备与未成功尝试

- 开始时完整曲库6首，[01](capture/01-library-before.jpg)。先在Windows原生向导创建新的`Documents/MusicCenterStopCapture-20261203/backups/rollback-current`，备份实际完成[02](capture/02-rollback-completed.jpg)。没有恢复之前日期的baseline。
- 0.1GB备份`backup-stop-01`在停止请求生效前已完成，[03](capture/03-backup-stop-ready.jpg)、[04](capture/04-short-backup-completed.jpg)保留这一事实，不算停止成功。
- 在本轮独立目录生成有效的16位、48kHz双声道静音WAV，1073741868字节，原版实际导入后临时曲库7首，[05](capture/05-sample-created.jpg)、[06](capture/06-sample-imported.jpg)。[生成脚本](setup-sample.ps1)拒绝覆盖已有文件，并检查剩余空间。
- 包含样例的1.1GB同卷备份`backup-stop-02`也在停止生效前完成，[07](capture/07-backup-large-ready.jpg)、[08](capture/08-one-gb-backup-completed.jpg)。该完整备份只读核对为23文件、1246084774字节，随后用作恢复停止测试源。
- 尝试只在本轮`compressed-backups`和空`restore-target`启用NTFS压缩以延长真实写入；`backup-stop-03`依然完成，未算停止成功。没有更改既有曲库、音频或备份的压缩属性。[准备脚本](setup-compressed-target.ps1)与[尝试记录](attempts.json)保留这一尝试；未捕获该次正式停止图。
- 最后在另一卷建立全新`F:\MusicCenterStopCapture-20261203`。备份写入独立`backup-stop-04`，[09](capture/09-backup-cross-volume-ready.jpg)；恢复使用C盘完整`backup-stop-02`，目标为F盘独立`restore-target`，[13](capture/13-restore-source-target.jpg)、[14](capture/14-restore-stop-ready.jpg)。两个流程实际开始后连续点击已知位置的“停止”，额外等待间隔200ms，两次均取得96%的确认框。这不是修改进度或人为注入状态。

远程路径输入曾因键盘符号映射而得到无效文件夹名，随后改用文件夹选择器导航树选择F卷；没有把文件夹选择错误作为业务运行失败证据。

## 原数据恢复及实际验收

停止测试后，使用本轮开始前新建的`rollback-current`原生恢复到原地址，[18](capture/18-final-rollback-ready.jpg)、[19](capture/19-final-rollback-completed.jpg)。完整歌曲列表回到原来的相同6首，[20](capture/20-final-library-six.jpg)，独立WAV不再登记在曲库中。

最终只读核对回退备份中6个`main.flac`与六首真实源文件的SHA-256多重集合完全相同（保留重复内容的数量）：四首原音乐目录中的FLAC，以及12月2日、12月3日两次ATRAC移动测试的源目录FLAC。实际输出`BASELINE_AUDIO_FILES=6`、`MATCHED_AUDIO_SHA256=6`、`PASS_ORIGINAL_AUDIO_CONTENT=True`，见[21](capture/21-original-audio-sha256.jpg)及[核验脚本](verify-final-audio.ps1)。

初次核验误用了元数据字段`packageRoot`（实际为`packageRootDir`），随后又错误假设备份`.audio`路径可原样映射到音乐目录。这两次只读查询失败后，检查真实布局，按已知六首源路径重新比较并通过；没有把失败查询记为通过，也没有因此修改音频。

另有[备份停止检查脚本](verify-backup-stop.ps1)、[恢复停止检查脚本](verify-restore-stop.ps1)。回退备份及独立测试资料保留在Windows；音频、曲库数据库、完整备份、构建产物和凭据均不上传。未追加播放、设备或Mac功能测试。

## 显示与校验

沿用[校准配置](../atrac-move/calibration.json)：远程1366×736、Music Center 96 DPI，关闭Retina优化和动态会话分辨率，采集窗口原图2732×1536。每张保存前解析JPEG尺寸，不符即拒绝；索引保存实际UTC时间、字节数和SHA-256。

结束后已用原生窗口菜单恢复右下角小窗口，操作截图实测1818×1044，不混入正式图集。运行`python3 validate.py`校验21张原图格式、尺寸、字节数、哈希、四个核心状态和图集链接。

本次只补参考和记录。Mac恢复的安全停止、停止回退及对应确认框仍待实现和验收；ATRAC停止、实际失败、部分成功参考属于下一项。
