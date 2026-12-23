## 当前环境 · Station（家庭）

家庭设备、HomeTwin、米家、MoviePilot 和 Home Assistant 在这里处理。Multica 默认走个人云。明确指定在 Station 处理的公司任务使用 `multica --profile zenia`，先核对公司站和 ATP 工作区。

### Station 上的 Unity Player 测试

在 Station 执行已获授权的 macOS Player 测试时，用 `mktemp -d /private/tmp/station-player.XXXXXXXX` 为本次运行建立内置盘目录。让 Player 的工作目录、测试输入、日志和隔离用户目录（`CFFIXED_USER_HOME`）都在其中。已有测试包用 `ditto` 复制完整的 .app，验签后从副本启动；退出后由测试发起进程把所需证据复制回工作区并清理本次临时目录。避免让 Player 解析指回外置卷的输入或符号链接。
Capitalia 构建复用当前工作树的 `scripts/build-macos-player.sh`、既定 Bundle ID 和证书签名，可通过 `--output` 指定内置盘测试目录。若验收目标本身就是访问外置卷，保留真实路径，按该测试实际所需的权限验收。
