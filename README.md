# Slint for Winc

为 Winc 添加 Slint 语法高亮、12 个代码片段、语言服务器和独立窗口预览。
最低要求为 Winc 0.3.1030。

## 快速开始

1. 在 Winc 中启用「插件」和「语言服务器」模块。
2. 打开「设置 → 插件 → 添加插件」，输入 Git 地址 `https://github.com/Adamska1008/winc-slint.git`，
   或选择本地 [plugins/slint](plugins/slint) 目录或打包好的 `winc-slint.zip`。
   若已安装试用版 `local.slint`，先停用它，再启用 `adamska1008.slint`，避免重复注册 Slint。
   按需允许运行 `slint-lsp` 和 `slint-viewer`。
3. 打开 [demo.slint](examples/demo.slint)。状态栏应显示 Slint。点击标签栏的预览图标，
   再点预览窗口中的 **Increment**。修改按钮文字并保存，窗口应自动刷新。

Winc 会在预览运行一小时后自动停止它，点击预览图标即可重新启动。
同一窗口内切换到另一个 `.slint` 文件时，若原预览仍在运行，第一次点击图标会停止原预览，
再次点击才会预览当前文件。

仅语法高亮和片段无需额外程序。补全、诊断等功能需要 `slint-lsp`，预览需要 `slint-viewer`。
可从 [Slint Releases](https://github.com/slint-ui/slint/releases/latest) 下载对应平台的工具，
解压到 PATH 中的目录并重启 Winc。更多用法见[插件说明](plugins/slint/README.zh-CN.md)。

### Windows 本地启动

使用默认用户目录安装 Winc 时，双击 `start-winc.cmd` 可打开一个带示例的新实例。
启动器优先使用 `.tools/lsp/slint-lsp.exe` 和 `.tools/viewer/slint-viewer.exe`，
只影响该实例的 PATH。工具和启动器均不进入插件 ZIP，插件仍需首次添加和启用。
从源码重新克隆时，需自行解压官方工具至上述目录或已有的 PATH 目录。

## 开发和验证

开发时通过「添加插件」加载 `plugins/slint` 为开发插件，避免反复安装 ZIP。
在仓库根目录执行以下命令。使用 [Winc 官方插件规范](https://github.com/DEEIX-AI/winc-registry/blob/main/docs/plugins/README.md)
及 [manifest schema](https://winc.si/schema/plugin.schema.json)。

```sh
winc plugin check plugins/slint
winc plugin pack plugins/slint -o winc-slint.zip
python tests/check.py
```

测试需要 Python 3、Winc CLI 和支持 `--check` 的 Slint Viewer（已测试 1.19.1）。
测试会检查打包内容、预览配置、示例和每个片段的默认展开。Windows 启动环境可另用
`start-winc.cmd --check` 检查。工具未加入系统 PATH 时，可在 PowerShell 中临时设置：

```powershell
$env:Path = "$env:LOCALAPPDATA\Programs\winc;$PWD\.tools\lsp;$PWD\.tools\viewer;$env:Path"
python tests/check.py
```

在编辑器中可用示例做以下检查。

- 输入 `slprop` 并接受补全，按 Tab 在类型、名称、默认值之间切换。
- 在 `clicked` 中输入 `root.`，补全应包含 `count`。撤销输入。
- 从 `root.count` 的 `count` 跳转到属性声明。
- 将 `width` 改成 `bad-width`，应看到未知属性诊断。撤销后诊断应消失。

插件 ID 为 `adamska1008.slint`，采用 [MIT 许可](plugins/slint/LICENSE)。
