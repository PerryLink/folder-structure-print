# folder-structure-print

Generate clean, copy-friendly folder tree text for README files and technical documentation.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
[![Build](https://github.com/PerryLink/folder-structure-print/actions/workflows/test.yml/badge.svg)](https://github.com/PerryLink/folder-structure-print/actions/workflows/test.yml)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/folder-structure-print&type=Date)](https://star-history.com/#PerryLink/folder-structure-print&Date)

**This project is an alternative to the classic `tree` command, but specifically optimized for README writing, technical documentation, and copy-paste friendly output using Python `pathlib` and recursive directory traversal.**

## Features

- 🌳 Generate readable directory trees for README files, docs, tutorials, and issue reports
- ✂️ Produce copy-friendly plain text output instead of terminal-only visuals
- 🧹 Ignore common noise such as `.git`, `__pycache__`, `node_modules`, `dist`, and `build`
- 🎛️ Support both `tree` and `indent` output styles
- 📏 Limit traversal depth with `--max-depth`
- 🧩 Add custom ignore rules with repeated `--ignore` flags
- 💾 Print to stdout or save directly to a file with `--output`
- ⚡ Lightweight Python CLI with minimal setup and cross-platform usage

## Quick Start

```bash
pip install git+https://github.com/PerryLink/folder-structure-print.git
folder-structure-print .
```

## FAQ

### Q: What problem does folder-structure-print solve?
A: It helps developers generate clean folder structure text quickly, so they do not need to manually write project trees in README files, technical docs, onboarding guides, or bug reports.

### Q: How is this different from the built-in `tree` command?
A: Traditional `tree` is useful for terminal inspection. folder-structure-print is designed for documentation workflows, stable plain-text output, and easier copy-paste into Markdown.

### Q: Can I ignore files and folders like `.git`, `node_modules`, or `*.log`?
A: Yes. The tool already skips common noisy paths by default, and you can add more patterns with `--ignore`.

### Q: Can I save the generated result to a file?
A: Yes. Use `--output structure.txt` to write the generated tree directly to a file.

### Q: Is it suitable for large repositories?
A: Yes. Use `--max-depth` and custom ignore rules together to keep the output focused, fast, and readable.

## Related Projects / Ecosystem

- [More open source projects by PerryLink](https://github.com/PerryLink)

## License

Apache License 2.0

---

# folder-structure-print

生成适合 README 与技术文档直接复制粘贴的目录树文本。

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
[![Build](https://github.com/PerryLink/folder-structure-print/actions/workflows/test.yml/badge.svg)](https://github.com/PerryLink/folder-structure-print/actions/workflows/test.yml)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/folder-structure-print&type=Date)](https://star-history.com/#PerryLink/folder-structure-print&Date)

**本项目可以视为经典 `tree` 命令的一种替代方案，但它专门针对 README 编写、技术文档展示与易复制粘贴输出做了优化，核心基于 Python `pathlib` 与递归目录遍历。**

## 核心特性

- 🌳 为 README、技术文档、教程和 Issue 报告生成清晰的目录树文本
- ✂️ 输出更适合复制粘贴的纯文本，而不只是终端视觉展示
- 🧹 默认忽略 `.git`、`__pycache__`、`node_modules`、`dist`、`build` 等常见噪音目录
- 🎛️ 支持 `tree` 与 `indent` 两种输出格式
- 📏 支持通过 `--max-depth` 控制扫描深度
- 🧩 支持多次使用 `--ignore` 添加自定义忽略规则
- 💾 可输出到终端，也可通过 `--output` 直接写入文件
- ⚡ 轻量级 Python CLI，安装简单，跨平台可用

## 极速开始

```bash
pip install git+https://github.com/PerryLink/folder-structure-print.git
folder-structure-print .
```

## 常见问题解答（FAQ）

### Q: 这个项目解决什么问题？
A: 它帮助开发者快速生成整洁的目录结构文本，避免在 README、技术文档、上手指南或 Bug 报告中手动编写项目树。

### Q: 它和系统自带的 `tree` 命令有什么区别？
A: 传统 `tree` 更适合终端查看，而 folder-structure-print 更强调文档工作流、稳定的纯文本输出，以及在 Markdown 中更好的复制粘贴体验。

### Q: 可以忽略 `.git`、`node_modules` 或 `*.log` 吗？
A: 可以。工具默认已忽略一批常见噪音路径，你也可以通过 `--ignore` 继续追加自己的匹配规则。

### Q: 可以把生成结果直接保存到文件吗？
A: 可以。使用 `--output structure.txt` 即可将目录树直接写入文件。

### Q: 这个工具适合大仓库吗？
A: 适合。建议结合 `--max-depth` 与自定义忽略规则一起使用，以保持输出聚焦、快速且可读。

## Related Projects / 推荐项目

- [PerryLink 的更多开源项目](https://github.com/PerryLink)

## 许可证

Apache License 2.0
