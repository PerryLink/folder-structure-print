"""
folder_structure_print - 项目目录结构打印工具

一个用于生成项目目录结构文本表示的 Python CLI 工具。
"""

__version__ = "0.1.0"
__author__ = "PerryLink"

# 导出核心函数供外部调用
from .core import scan_directory, format_tree, TreeNode

__all__ = ["scan_directory", "format_tree", "TreeNode", "__version__"]
