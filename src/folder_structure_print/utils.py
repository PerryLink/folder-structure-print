import fnmatch
from pathlib import Path
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from .core import TreeNode


def get_default_ignore_patterns() -> List[str]:
    return [
        ".git",
        ".venv",
        "venv",
        "__pycache__",
        "*.pyc",
        "*.pyo",
        "node_modules",
        ".DS_Store",
        ".idea",
        ".vscode",
        "*.egg-info",
        "dist",
        "build",
    ]


def should_ignore(path: Path, patterns: List[str]) -> bool:
    return any(fnmatch.fnmatch(path.name, pattern) for pattern in patterns)


def format_tree_ascii(
    node: "TreeNode",
    prefix: str = "",
    is_last: bool = True,
    *,
    is_root: Optional[bool] = None,
) -> str:
    name = f"{node.name}/" if node.is_dir else node.name
    if is_root is None:
        is_root = prefix == ""

    if is_root:
        lines = [name]
        next_prefix = ""
    else:
        lines = [f"{prefix}{'└── ' if is_last else '├── '}{name}"]
        next_prefix = prefix + ("    " if is_last else "│   ")

    if not node.is_dir or not node.children:
        return "\n".join(lines)

    for index, child in enumerate(node.children):
        lines.append(
            format_tree_ascii(
                child,
                next_prefix,
                index == len(node.children) - 1,
                is_root=False,
            )
        )
    return "\n".join(lines)


def format_tree_indent(node: "TreeNode", level: int = 0, indent: str = "  ") -> str:
    name = f"{node.name}/" if node.is_dir else node.name
    lines = [f"{indent * level}{name}"]
    for child in node.children:
        lines.append(format_tree_indent(child, level + 1, indent))
    return "\n".join(lines)
