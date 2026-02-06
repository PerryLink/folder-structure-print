from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

from .utils import (
    format_tree_ascii,
    format_tree_indent,
    get_default_ignore_patterns,
    should_ignore,
)


@dataclass
class TreeNode:
    name: str
    is_dir: bool
    children: List["TreeNode"] = field(default_factory=list)


def scan_directory(
    path: Path,
    max_depth: Optional[int] = None,
    ignore_patterns: Optional[List[str]] = None,
    current_depth: int = 0,
    show_hidden: bool = False,
) -> TreeNode:
    if ignore_patterns is None:
        ignore_patterns = get_default_ignore_patterns()

    node = TreeNode(name=path.name or str(path), is_dir=path.is_dir())
    if not path.is_dir():
        return node
    if max_depth is not None and current_depth >= max_depth:
        return node

    try:
        items = sorted(path.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
    except PermissionError:
        return node

    for item in items:
        if not show_hidden and item.name.startswith("."):
            continue
        if should_ignore(item, ignore_patterns):
            continue
        if item.is_symlink():
            continue

        if item.is_dir():
            node.children.append(
                scan_directory(
                    item,
                    max_depth=max_depth,
                    ignore_patterns=ignore_patterns,
                    current_depth=current_depth + 1,
                    show_hidden=show_hidden,
                )
            )
        else:
            node.children.append(TreeNode(name=item.name, is_dir=False))

    return node


def format_tree(node: TreeNode, format_type: str) -> str:
    if format_type == "tree":
        return format_tree_ascii(node)
    if format_type == "indent":
        return format_tree_indent(node)
    raise ValueError("format_type must be 'tree' or 'indent'")
