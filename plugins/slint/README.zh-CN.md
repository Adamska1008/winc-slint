# Slint for Winc

打开 `.slint` 文件即可使用 Slint 高亮、注释、缩进和代码片段。
高亮支持组件、属性、回调、单位、颜色、双向绑定、字符串插值和嵌套注释。

## 补全和预览

从 [Slint 发布页](https://github.com/slint-ui/slint/releases/latest) 下载所需工具。
将解压后的程序所在目录加入 PATH，重启 Winc，启用本插件，按提示批准所需进程。

- **语言服务**　启用 Winc 的语言服务器模块，使用 `slint-lsp` 提供补全、诊断、悬停、定义跳转和格式化。
- **预览**　打开本地 `.slint` 文件，点击标签栏预览图标或运行「Slint：预览当前文件」。
  命令会保存当前文件并启动 `slint-viewer --auto-reload`。保存文件即可刷新。
  有多个导出组件时默认显示最后一个。远程项目不显示预览按钮。

预览运行时，点击同一图标或关闭预览窗口即可停止。即使在同一 Winc 窗口中切换到另一个
`.slint` 文件，第一次点击仍会停止原预览，再点一次才会预览新文件。
Winc 会在一小时后自动停止预览。要继续预览，再点一次图标即可。

两个工具分别安装，互不依赖。若功能不可用，检查状态栏是否显示 Slint、对应模块和权限是否已开启，
以及终端能否运行 `slint-lsp --version` 或 `slint-viewer --version`。

## 代码片段

输入前缀并接受补全，按 Tab 切换占位符。也可使用「插入代码片段」。

| 前缀 | 内容 | 前缀 | 内容 |
| --- | --- | --- | --- |
| `slwin` | 导出窗口 | `slcomp` | 自定义组件 |
| `slimport` | 导入标准控件 | `slprop` | 属性声明 |
| `slcb` | 回调声明 | `slfn` | 函数 |
| `slcol` | 垂直布局 | `slrow` | 水平布局 |
| `sltext` | 文本 | `slbtn` | 带点击处理的按钮 |
| `slif` | 条件元素 | `slfor` | 循环元素 |

使用 `slbtn` 前需从 `std-widgets.slint` 导入 `Button`，可用 `slimport`。
