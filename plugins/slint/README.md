# Slint for Winc

[简体中文](README.zh-CN.md)

Open a `.slint` file to use syntax highlighting, comment toggling, indentation and snippets.
Highlighting covers components, properties, callbacks, units, colors, two-way bindings,
interpolated strings and nested comments.

## Optional tools

Download the tools you need from [Slint releases](https://github.com/slint-ui/slint/releases/latest).
Extract the binaries, add their directories to PATH and restart Winc. Enable the plugin
and allow the corresponding process when prompted. Each tool works independently.

- **Language support** — Enable Winc's language server module and use `slint-lsp` for
  completion, diagnostics, hover information, go to definition and formatting.
- **Preview** — Open a local `.slint` file and use the preview icon on the tab bar or
  run **Slint: Preview File**. This saves the file and starts `slint-viewer --auto-reload`
  in a separate window. Save to refresh.
  The viewer defaults to the last exported component. Preview is hidden for remote projects.

Click the icon again or close the preview window to stop. If you switch to another
`.slint` file in the same Winc window while a preview is running, the first click
stops the previous preview. Click again to preview the new file.
Winc stops the preview after one hour. Click the icon to restart it.

If a tool fails to start, check that the status bar shows Slint, verify the module
and permissions and run `slint-lsp --version` or `slint-viewer --version` in a terminal.

## Snippets

Accept a prefix in the completion list and press Tab to move between placeholders.
The Insert Snippet command also lists these snippets.

| Prefix | Expansion | Prefix | Expansion |
| --- | --- | --- | --- |
| `slwin` | Exported window | `slcomp` | Component |
| `slimport` | Widget import | `slprop` | Property |
| `slcb` | Callback | `slfn` | Function |
| `slcol` | Vertical layout | `slrow` | Horizontal layout |
| `sltext` | Text | `slbtn` | Button with click handler |
| `slif` | Conditional element | `slfor` | Repeated text |

Use `slimport` to import `Button` from `std-widgets.slint` before using `slbtn`.
