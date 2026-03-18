# folder-structure-print 实现计划

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**目标：** 创建一个 Python CLI 工具，用于生成项目目录结构的文本表示，支持两种输出格式和灵活的配置选项。

**架构：** 采用模块化设计，将 CLI 参数解析、核心遍历逻辑、格式化输出分离到不同模块。使用 pathlib 进行文件系统操作，rich 库提供友好的用户界面。遵循 TDD 原则，先写测试再实现功能。

**技术栈：** Python 3.8+, pathlib, argparse, rich, pytest, poetry

---

## Milestone 1: 项目脚手架和基础设施

### Task 1.1: 初始化项目结构

**Files:**
- Create: `pyproject.toml`
- Create: `.gitignore`
- Create: `src/folder_structure_print/__init__.py`
- Create: `src/folder_structure_print/__main__.py`
- Create: `src/folder_structure_print/cli.py`
- Create: `src/folder_structure_print/core.py`
- Create: `src/folder_structure_print/utils.py`
- Create: `tests/__init__.py`
- Create: `tests/test_core.py`
- Create: `tests/test_utils.py`

**Step 1: 创建 pyproject.toml**

```toml
[tool.poetry]
name = "folder-structure-print"
version = "0.1.0"
description = "A CLI tool to generate text representation of folder structures"
authors = ["PerryLink <novelnexusai@outlook.com>"]
readme = "README.md"
packages = [{include = "folder_structure_print", from = "src"}]

[tool.poetry.dependencies]
python = "^3.8"
rich = "^13.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.0"
pytest-cov = "^4.0"
black = "^23.0"

[tool.poetry.scripts]
folder-structure-print = "folder_structure_print.cli:main"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

**Step 2: 创建 .gitignore**

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
.venv/
venv/
ENV/
env/

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# Testing
.pytest_cache/
.coverage
htmlcov/

# OS
.DS_Store
Thumbs.db
```

**Step 3: 创建包初始化文件**

```python
# src/folder_structure_print/__init__.py
"""folder-structure-print - A CLI tool to generate folder structure text."""

__version__ = "0.1.0"
```

**Step 4: 创建空的模块文件**

```python
# src/folder_structure_print/__main__.py
"""Entry point for python -m folder_structure_print."""

from folder_structure_print.cli import main

if __name__ == "__main__":
    main()
```

```python
# src/folder_structure_print/cli.py
"""CLI interface for folder-structure-print."""

def main():
    """Main entry point."""
    pass
```

```python
# src/folder_structure_print/core.py
"""Core directory scanning and tree generation logic."""
pass
```

```python
# src/folder_structure_print/utils.py
"""Utility functions for formatting and filtering."""
pass
```

```python
# tests/__init__.py
"""Test suite for folder-structure-print."""
pass
```

```python
# tests/test_core.py
"""Tests for core module."""
pass
```

```python
# tests/test_utils.py
"""Tests for utils module."""
pass
```

**Step 5: 初始化 git 仓库并提交**

```bash
git init
git add .
git commit -m "chore: initialize project structure"
```

**Step 6: 安装依赖**

Run: `poetry install`
Expected: 依赖安装成功，虚拟环境创建完成

**Step 7: 验证安装**

Run: `poetry run python -m folder_structure_print`
Expected: 程序运行但无输出（main 函数为空）

---

## Milestone 2: 核心遍历功能

### Task 2.1: 实现默认忽略模式

**Files:**
- Modify: `src/folder_structure_print/utils.py`
- Modify: `tests/test_utils.py`

**Step 1: 编写测试 - 获取默认忽略模式**

```python
# tests/test_utils.py
import pytest
from folder_structure_print.utils import get_default_ignore_patterns


def test_get_default_ignore_patterns_returns_list():
    """测试返回列表类型"""
    patterns = get_default_ignore_patterns()
    assert isinstance(patterns, list)
    assert len(patterns) > 0


def test_get_default_ignore_patterns_contains_common_patterns():
    """测试包含常见的忽略模式"""
    patterns = get_default_ignore_patterns()
    assert '.git' in patterns
    assert '__pycache__' in patterns
    assert 'node_modules' in patterns
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_utils.py::test_get_default_ignore_patterns_returns_list -v`
Expected: FAIL - ImportError 或 function not defined

**Step 3: 实现最小功能**

```python
# src/folder_structure_print/utils.py
"""Utility functions for formatting and filtering."""

from typing import List


def get_default_ignore_patterns() -> List[str]:
    """
    返回默认的忽略模式列表。

    Returns:
        List[str]: 默认忽略的文件/目录模式
    """
    return [
        '.git',
        '.venv',
        'venv',
        '__pycache__',
        '*.pyc',
        '*.pyo',
        'node_modules',
        '.DS_Store',
        '.idea',
        '.vscode',
        '*.egg-info',
        'dist',
        'build',
    ]
```

**Step 4: 运行测试验证通过**

Run: `poetry run pytest tests/test_utils.py -v`
Expected: PASS - 所有测试通过

**Step 5: 提交**

```bash
git add src/folder_structure_print/utils.py tests/test_utils.py
git commit -m "feat: add default ignore patterns"
```

---

### Task 2.2: 实现忽略规则匹配

**Files:**
- Modify: `src/folder_structure_print/utils.py`
- Modify: `tests/test_utils.py`

**Step 1: 编写测试 - 忽略规则匹配**

```python
# tests/test_utils.py (追加)
from pathlib import Path
from folder_structure_print.utils import should_ignore


def test_should_ignore_exact_match():
    """测试精确匹配"""
    path = Path('.git')
    patterns = ['.git', '__pycache__']
    assert should_ignore(path, patterns) is True


def test_should_ignore_wildcard_match():
    """测试通配符匹配"""
    path = Path('test.pyc')
    patterns = ['*.pyc']
    assert should_ignore(path, patterns) is True


def test_should_ignore_no_match():
    """测试不匹配的情况"""
    path = Path('main.py')
    patterns = ['.git', '*.pyc']
    assert should_ignore(path, patterns) is False


def test_should_ignore_directory():
    """测试目录匹配"""
    path = Path('node_modules')
    patterns = ['node_modules']
    assert should_ignore(path, patterns) is True
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_utils.py::test_should_ignore_exact_match -v`
Expected: FAIL - ImportError 或 function not defined

**Step 3: 实现最小功能**

```python
# src/folder_structure_print/utils.py (追加)
from pathlib import Path
import fnmatch


def should_ignore(path: Path, patterns: List[str]) -> bool:
    """
    判断路径是否应该被忽略。

    Args:
        path: 文件或目录路径
        patterns: 忽略模式列表（支持通配符）

    Returns:
        bool: 如果应该忽略返回 True，否则返回 False
    """
    name = path.name

    for pattern in patterns:
        # 精确匹配或通配符匹配
        if fnmatch.fnmatch(name, pattern):
            return True

    return False
```

**Step 4: 运行测试验证通过**

Run: `poetry run pytest tests/test_utils.py -v`
Expected: PASS - 所有测试通过

**Step 5: 提交**

```bash
git add src/folder_structure_print/utils.py tests/test_utils.py
git commit -m "feat: add ignore pattern matching"
```

---

### Task 2.3: 实现树节点数据结构

**Files:**
- Modify: `src/folder_structure_print/core.py`
- Modify: `tests/test_core.py`

**Step 1: 编写测试 - TreeNode 数据类**

```python
# tests/test_core.py
import pytest
from folder_structure_print.core import TreeNode


def test_treenode_creation():
    """测试 TreeNode 创建"""
    node = TreeNode(name='test.py', is_dir=False, children=[])
    assert node.name == 'test.py'
    assert node.is_dir is False
    assert node.children == []


def test_treenode_directory_with_children():
    """测试目录节点包含子节点"""
    child1 = TreeNode(name='file1.py', is_dir=False, children=[])
    child2 = TreeNode(name='file2.py', is_dir=False, children=[])
    parent = TreeNode(name='src', is_dir=True, children=[child1, child2])

    assert parent.is_dir is True
    assert len(parent.children) == 2
    assert parent.children[0].name == 'file1.py'
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_core.py::test_treenode_creation -v`
Expected: FAIL - ImportError 或 class not defined

**Step 3: 实现最小功能**

```python
# src/folder_structure_print/core.py
"""Core directory scanning and tree generation logic."""

from dataclasses import dataclass
from typing import List


@dataclass
class TreeNode:
    """
    树节点数据结构，表示文件或目录。

    Attributes:
        name: 文件或目录名称
        is_dir: 是否为目录
        children: 子节点列表（仅目录有子节点）
    """
    name: str
    is_dir: bool
    children: List['TreeNode']
```

**Step 4: 运行测试验证通过**

Run: `poetry run pytest tests/test_core.py -v`
Expected: PASS - 所有测试通过

**Step 5: 提交**

```bash
git add src/folder_structure_print/core.py tests/test_core.py
git commit -m "feat: add TreeNode data structure"
```

---

### Task 2.4: 实现目录扫描核心逻辑（第1部分 - 测试）

**Files:**
- Modify: `src/folder_structure_print/core.py`
- Modify: `tests/test_core.py`

**Step 1: 编写测试 - 基础目录扫描**

```python
# tests/test_core.py (追加)
from pathlib import Path
import tempfile
from folder_structure_print.core import scan_directory


def test_scan_directory_empty():
    """测试扫描空目录"""
    with tempfile.TemporaryDirectory() as tmpdir:
        result = scan_directory(Path(tmpdir))
        assert result.is_dir is True
        assert len(result.children) == 0


def test_scan_directory_with_files():
    """测试扫描包含文件的目录"""
    with tempfile.TemporaryDirectory() as tmpdir:
        (Path(tmpdir) / 'file1.txt').touch()
        (Path(tmpdir) / 'file2.py').touch()

        result = scan_directory(Path(tmpdir))
        assert result.is_dir is True
        assert len(result.children) == 2

        names = {child.name for child in result.children}
        assert 'file1.txt' in names
        assert 'file2.py' in names


def test_scan_directory_with_subdirs():
    """测试扫描包含子目录的目录"""
    with tempfile.TemporaryDirectory() as tmpdir:
        subdir = Path(tmpdir) / 'subdir'
        subdir.mkdir()
        (subdir / 'nested.txt').touch()

        result = scan_directory(Path(tmpdir))
        assert len(result.children) == 1
        assert result.children[0].name == 'subdir'
        assert result.children[0].is_dir is True
        assert len(result.children[0].children) == 1
        assert result.children[0].children[0].name == 'nested.txt'
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_core.py::test_scan_directory_empty -v`
Expected: FAIL - ImportError 或 function not defined

---

### Task 2.5: 实现目录扫描核心逻辑（第2部分 - 更多测试）

**Step 1: 编写更多测试**

```python
# tests/test_core.py (继续追加)
def test_scan_directory_respects_ignore_patterns():
    """测试忽略规则生效"""
    with tempfile.TemporaryDirectory() as tmpdir:
        (Path(tmpdir) / 'keep.py').touch()
        (Path(tmpdir) / 'ignore.pyc').touch()
        pycache = Path(tmpdir) / '__pycache__'
        pycache.mkdir()

        result = scan_directory(
            Path(tmpdir),
            ignore_patterns=['*.pyc', '__pycache__']
        )
        assert len(result.children) == 1
        assert result.children[0].name == 'keep.py'


def test_scan_directory_max_depth():
    """测试深度限制"""
    with tempfile.TemporaryDirectory() as tmpdir:
        level1 = Path(tmpdir) / 'level1'
        level1.mkdir()
        level2 = level1 / 'level2'
        level2.mkdir()
        (level2 / 'deep.txt').touch()

        result = scan_directory(Path(tmpdir), max_depth=1)
        assert len(result.children) == 1
        assert result.children[0].name == 'level1'
        assert len(result.children[0].children) == 0
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_core.py -k scan_directory -v`
Expected: FAIL - 所有 scan_directory 测试失败

---

### Task 2.6: 实现目录扫描核心逻辑（第3部分 - 实现）

**Step 1: 实现 scan_directory 函数**

```python
# src/folder_structure_print/core.py (追加)
from pathlib import Path
from typing import Optional, List
from folder_structure_print.utils import should_ignore, get_default_ignore_patterns


def scan_directory(
    path: Path,
    max_depth: Optional[int] = None,
    ignore_patterns: Optional[List[str]] = None,
    current_depth: int = 0,
    show_hidden: bool = False
) -> TreeNode:
    """
    递归扫描目录，生成树形结构。

    Args:
        path: 目标路径
        max_depth: 最大深度限制（None 表示无限制）
        ignore_patterns: 忽略模式列表（None 使用默认）
        current_depth: 当前深度（内部使用）
        show_hidden: 是否显示隐藏文件

    Returns:
        TreeNode: 树形数据结构
    """
    if ignore_patterns is None:
        ignore_patterns = get_default_ignore_patterns()

    node = TreeNode(
        name=path.name if path.name else str(path),
        is_dir=path.is_dir(),
        children=[]
    )

    if not path.is_dir():
        return node

    if max_depth is not None and current_depth >= max_depth:
        return node

    try:
        items = sorted(
            path.iterdir(),
            key=lambda p: (not p.is_dir(), p.name.lower())
        )

        for item in items:
            if not show_hidden and item.name.startswith('.'):
                continue

            if should_ignore(item, ignore_patterns):
                continue

            if item.is_symlink():
                continue

            if item.is_dir():
                child = scan_directory(
                    item,
                    max_depth=max_depth,
                    ignore_patterns=ignore_patterns,
                    current_depth=current_depth + 1,
                    show_hidden=show_hidden
                )
                node.children.append(child)
            else:
                node.children.append(TreeNode(
                    name=item.name,
                    is_dir=False,
                    children=[]
                ))

    except PermissionError:
        pass

    return node
```

**Step 2: 运行测试验证通过**

Run: `poetry run pytest tests/test_core.py -v`
Expected: PASS - 所有测试通过

**Step 3: 提交**

```bash
git add src/folder_structure_print/core.py tests/test_core.py
git commit -m "feat: implement directory scanning logic"
```

---

## Milestone 3: 格式化输出和 CLI

### Task 3.1: 实现 ASCII 树形格式化（第1部分 - 测试）

**Files:**
- Modify: `src/folder_structure_print/utils.py`
- Modify: `tests/test_utils.py`

**Step 1: 编写测试**

```python
# tests/test_utils.py (追加)
from folder_structure_print.utils import format_tree_ascii
from folder_structure_print.core import TreeNode


def test_format_tree_ascii_single_file():
    """测试单个文件的格式化"""
    node = TreeNode(name='test.py', is_dir=False, children=[])
    result = format_tree_ascii(node)
    assert 'test.py' in result


def test_format_tree_ascii_directory_with_files():
    """测试目录和文件的格式化"""
    child1 = TreeNode(name='file1.py', is_dir=False, children=[])
    child2 = TreeNode(name='file2.py', is_dir=False, children=[])
    parent = TreeNode(name='src', is_dir=True, children=[child1, child2])

    result = format_tree_ascii(parent)
    assert 'src/' in result
    assert '├──' in result or '└──' in result
    assert 'file1.py' in result
    assert 'file2.py' in result
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_utils.py::test_format_tree_ascii_single_file -v`
Expected: FAIL - ImportError 或 function not defined

---

### Task 3.2: 实现 ASCII 树形格式化（第2部分 - 实现）

**Step 1: 实现格式化函数**

```python
# src/folder_structure_print/utils.py (追加)
from folder_structure_print.core import TreeNode


def format_tree_ascii(
    node: TreeNode,
    prefix: str = '',
    is_last: bool = True
) -> str:
    """
    使用 ASCII 字符格式化树形结构。

    Args:
        node: 树节点
        prefix: 前缀字符串（用于递归）
        is_last: 是否为最后一个子节点

    Returns:
        str: 格式化后的文本
    """
    lines = []

    if not prefix:
        name = node.name + '/' if node.is_dir else node.name
        lines.append(name)
    else:
        connector = '└── ' if is_last else '├── '
        name = node.name + '/' if node.is_dir else node.name
        lines.append(prefix + connector + name)

    if node.is_dir and node.children:
        extension = '    ' if is_last else '│   '
        new_prefix = prefix + extension if prefix else ''

        for i, child in enumerate(node.children):
            is_last_child = (i == len(node.children) - 1)
            lines.append(format_tree_ascii(child, new_prefix, is_last_child))

    return '\n'.join(lines)
```

**Step 2: 运行测试验证通过**

Run: `poetry run pytest tests/test_utils.py -k ascii -v`
Expected: PASS - 所有 ASCII 相关测试通过

**Step 3: 提交**

```bash
git add src/folder_structure_print/utils.py tests/test_utils.py
git commit -m "feat: implement ASCII tree formatting"
```

---

### Task 3.3: 实现缩进格式化

**Files:**
- Modify: `src/folder_structure_print/utils.py`
- Modify: `tests/test_utils.py`

**Step 1: 编写测试**

```python
# tests/test_utils.py (追加)
from folder_structure_print.utils import format_tree_indent


def test_format_tree_indent_single_file():
    """测试单个文件的缩进格式化"""
    node = TreeNode(name='test.py', is_dir=False, children=[])
    result = format_tree_indent(node)
    assert result == 'test.py'


def test_format_tree_indent_directory_with_files():
    """测试目录和文件的缩进格式化"""
    child1 = TreeNode(name='file1.py', is_dir=False, children=[])
    child2 = TreeNode(name='file2.py', is_dir=False, children=[])
    parent = TreeNode(name='src', is_dir=True, children=[child1, child2])

    result = format_tree_indent(parent)
    lines = result.split('\n')

    assert 'src/' in lines[0]
    assert '  file1.py' in result
    assert '  file2.py' in result
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_utils.py::test_format_tree_indent_single_file -v`
Expected: FAIL - ImportError 或 function not defined

**Step 3: 实现最小功能**

```python
# src/folder_structure_print/utils.py (追加)
def format_tree_indent(
    node: TreeNode,
    level: int = 0,
    indent: str = '  '
) -> str:
    """
    使用缩进格式化树形结构。

    Args:
        node: 树节点
        level: 当前缩进级别
        indent: 缩进字符串（默认两个空格）

    Returns:
        str: 格式化后的文本
    """
    lines = []

    prefix = indent * level
    name = node.name + '/' if node.is_dir else node.name
    lines.append(prefix + name)

    if node.is_dir and node.children:
        for child in node.children:
            lines.append(format_tree_indent(child, level + 1, indent))

    return '\n'.join(lines)
```

**Step 4: 运行测试验证通过**

Run: `poetry run pytest tests/test_utils.py -k indent -v`
Expected: PASS - 所有缩进相关测试通过

**Step 5: 提交**

```bash
git add src/folder_structure_print/utils.py tests/test_utils.py
git commit -m "feat: implement indent formatting"
```

---

### Task 3.4: 实现格式化统一接口

**Files:**
- Modify: `src/folder_structure_print/core.py`
- Modify: `tests/test_core.py`

**Step 1: 编写测试**

```python
# tests/test_core.py (追加)
from folder_structure_print.core import format_tree


def test_format_tree_ascii_format():
    """测试 ASCII 格式输出"""
    child = TreeNode(name='file.py', is_dir=False, children=[])
    parent = TreeNode(name='src', is_dir=True, children=[child])

    result = format_tree(parent, 'tree')
    assert 'src/' in result
    assert 'file.py' in result
    assert '└──' in result or '├──' in result


def test_format_tree_indent_format():
    """测试缩进格式输出"""
    child = TreeNode(name='file.py', is_dir=False, children=[])
    parent = TreeNode(name='src', is_dir=True, children=[child])

    result = format_tree(parent, 'indent')
    assert 'src/' in result
    assert '  file.py' in result


def test_format_tree_invalid_format():
    """测试无效格式抛出异常"""
    node = TreeNode(name='test', is_dir=True, children=[])

    with pytest.raises(ValueError):
        format_tree(node, 'invalid')
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_core.py::test_format_tree_ascii_format -v`
Expected: FAIL - ImportError 或 function not defined

**Step 3: 实现最小功能**

```python
# src/folder_structure_print/core.py (追加)
from folder_structure_print.utils import format_tree_ascii, format_tree_indent


def format_tree(node: TreeNode, format_type: str) -> str:
    """
    将树形数据格式化为文本。

    Args:
        node: 树节点
        format_type: 格式类型（'tree' 或 'indent'）

    Returns:
        str: 格式化后的文本

    Raises:
        ValueError: 如果格式类型无效
    """
    if format_type == 'tree':
        return format_tree_ascii(node)
    elif format_type == 'indent':
        return format_tree_indent(node)
    else:
        raise ValueError(
            f"Invalid format type: {format_type}. "
            f"Must be 'tree' or 'indent'."
        )
```

**Step 4: 运行测试验证通过**

Run: `poetry run pytest tests/test_core.py -k format_tree -v`
Expected: PASS - 所有格式化接口测试通过

**Step 5: 提交**

```bash
git add src/folder_structure_print/core.py tests/test_core.py
git commit -m "feat: add unified formatting interface"
```

---

### Task 3.5: 实现 CLI 参数解析和主流程

**Files:**
- Modify: `src/folder_structure_print/cli.py`

**Step 1: 实现 CLI 主函数**

```python
# src/folder_structure_print/cli.py
"""CLI interface for folder-structure-print."""

import argparse
import sys
from pathlib import Path
from rich.console import Console
from rich.panel import Panel

from folder_structure_print.core import scan_directory, format_tree
from folder_structure_print.utils import get_default_ignore_patterns


console = Console()


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description='Generate text representation of folder structures',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        'path',
        nargs='?',
        default='.',
        help='Directory path to scan (default: current directory)'
    )

    parser.add_argument(
        '--format', '-f',
        choices=['tree', 'indent'],
        default='tree',
        help='Output format: tree (ASCII) or indent (default: tree)'
    )

    parser.add_argument(
        '--output', '-o',
        help='Output file path (default: print to terminal)'
    )

    parser.add_argument(
        '--max-depth', '-d',
        type=int,
        help='Maximum depth to traverse (default: unlimited)'
    )

    parser.add_argument(
        '--ignore', '-i',
        action='append',
        dest='ignore_patterns',
        help='Additional ignore patterns (can be used multiple times)'
    )

    parser.add_argument(
        '--show-hidden',
        action='store_true',
        help='Show hidden files (default: false)'
    )

    args = parser.parse_args()

    # 验证路径
    target_path = Path(args.path).resolve()
    if not target_path.exists():
        console.print(
            f"[red]Error:[/red] Path does not exist: {target_path}",
            style="bold"
        )
        sys.exit(1)

    if not target_path.is_dir():
        console.print(
            f"[red]Error:[/red] Path is not a directory: {target_path}",
            style="bold"
        )
        sys.exit(1)

    # 准备忽略模式
    ignore_patterns = get_default_ignore_patterns()
    if args.ignore_patterns:
        ignore_patterns.extend(args.ignore_patterns)

    # 扫描目录
    try:
        tree = scan_directory(
            target_path,
            max_depth=args.max_depth,
            ignore_patterns=ignore_patterns,
            show_hidden=args.show_hidden
        )
    except Exception as e:
        console.print(
            f"[red]Error:[/red] Failed to scan directory: {e}",
            style="bold"
        )
        sys.exit(1)

    # 格式化输出
    try:
        output_text = format_tree(tree, args.format)
    except Exception as e:
        console.print(
            f"[red]Error:[/red] Failed to format output: {e}",
            style="bold"
        )
        sys.exit(1)

    # 输出结果
    if args.output:
        try:
            output_file = Path(args.output)
            output_file.write_text(output_text, encoding='utf-8')
            console.print(
                f"[green]Success:[/green] Output saved to {output_file}",
                style="bold"
            )
        except Exception as e:
            console.print(
                f"[red]Error:[/red] Failed to write output file: {e}",
                style="bold"
            )
            sys.exit(2)
    else:
        console.print(output_text)


if __name__ == "__main__":
    main()
```

**Step 2: 测试 CLI 基本功能**

Run: `poetry run folder-structure-print --help`
Expected: 显示帮助信息

Run: `poetry run folder-structure-print .`
Expected: 显示当前目录结构

Run: `poetry run folder-structure-print . --format indent`
Expected: 使用缩进格式显示

**Step 3: 提交**

```bash
git add src/folder_structure_print/cli.py
git commit -m "feat: implement CLI interface"
```

---

## Milestone 4: 完善和发布准备

### Task 4.1: 编写 README 文档

**Files:**
- Create: `README.md`

**Step 1: 创建 README**

```markdown
# folder-structure-print

一个用于生成项目目录结构文本表示的 Python CLI 工具，让你轻松在文档中展示项目结构。

## 特性

- 🌳 支持两种输出格式：ASCII 树形和简单缩进
- 🚫 智能忽略常见无关文件（.git、__pycache__ 等）
- 🎯 可自定义忽略模式
- 📏 支持深度限制
- 💾 可输出到文件或终端
- 🎨 友好的彩色错误提示

## 安装

```bash
pip install folder-structure-print
```

或使用 Poetry：

```bash
poetry add folder-structure-print
```

## 使用方法

### 基础用法

```bash
# 扫描当前目录
folder-structure-print

# 扫描指定目录
folder-structure-print /path/to/project
```

### 输出格式

```bash
# ASCII 树形格式（默认）
folder-structure-print . --format tree

# 简单缩进格式
folder-structure-print . --format indent
```

### 高级选项

```bash
# 限制深度
folder-structure-print . --max-depth 3

# 保存到文件
folder-structure-print . --output structure.txt

# 显示隐藏文件
folder-structure-print . --show-hidden

# 添加自定义忽略模式
folder-structure-print . --ignore "*.log" --ignore "temp/"
```

## 输出示例

### Tree 格式

```
my-project/
├── src/
│   ├── main.py
│   └── utils.py
├── tests/
│   └── test_main.py
├── README.md
└── pyproject.toml
```

### Indent 格式

```
my-project/
  src/
    main.py
    utils.py
  tests/
    test_main.py
  README.md
  pyproject.toml
```

## 开发

```bash
# 克隆仓库
git clone https://github.com/PerryLink/folder-structure-print.git
cd folder-structure-print

# 安装依赖
poetry install

# 运行测试
poetry run pytest

# 运行测试并查看覆盖率
poetry run pytest --cov=folder_structure_print --cov-report=html
```

## 许可证

MIT License
```

**Step 2: 提交**

```bash
git add README.md
git commit -m "docs: add README"
```

---

### Task 4.2: 添加 LICENSE 文件

**Files:**
- Create: `LICENSE`

**Step 1: 创建 MIT License**

```
MIT License

Copyright (c) 2026 [PerryLink]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**Step 2: 提交**

```bash
git add LICENSE
git commit -m "chore: add MIT license"
```

---

### Task 4.3: 补充测试用例和提高覆盖率

**Files:**
- Modify: `tests/test_cli.py` (新建)

**Step 1: 创建 CLI 集成测试**

```python
# tests/test_cli.py
"""Integration tests for CLI."""

import pytest
from pathlib import Path
import tempfile
from folder_structure_print.cli import main
import sys


def test_cli_help(capsys, monkeypatch):
    """测试帮助信息"""
    monkeypatch.setattr(sys, 'argv', ['folder-structure-print', '--help'])

    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert 'usage:' in captured.out.lower()


def test_cli_nonexistent_path(capsys, monkeypatch):
    """测试不存在的路径"""
    monkeypatch.setattr(
        sys, 'argv',
        ['folder-structure-print', '/nonexistent/path']
    )

    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 1
```

**Step 2: 运行测试**

Run: `poetry run pytest tests/test_cli.py -v`
Expected: PASS

**Step 3: 检查覆盖率**

Run: `poetry run pytest --cov=folder_structure_print --cov-report=term-missing`
Expected: 覆盖率 > 80%

**Step 4: 提交**

```bash
git add tests/test_cli.py
git commit -m "test: add CLI integration tests"
```

---

### Task 4.4: 最终验证和清理

**Step 1: 运行所有测试**

Run: `poetry run pytest -v`
Expected: 所有测试通过

**Step 2: 检查代码格式**

Run: `poetry run black src/ tests/`
Expected: 代码格式化完成

**Step 3: 测试安装和运行**

```bash
poetry build
pip install dist/folder_structure_print-0.1.0-py3-none-any.whl
folder-structure-print --help
```

Expected: 安装成功，命令可用

**Step 4: 最终提交**

```bash
git add .
git commit -m "chore: final cleanup and verification"
git tag v0.1.0
```

---

## 执行完成后的后续步骤

1. **发布到 PyPI**
   ```bash
   poetry publish --build
   ```

2. **创建 GitHub Release**
   - 推送代码和标签到 GitHub
   - 创建 Release 并附上说明

3. **录制演示 GIF**
   - 使用 asciinema 录制使用演示
   - 添加到 README

4. **社交媒体宣传**
   - 在 Twitter、Reddit 等平台分享
   - 提交到 awesome-python 等列表

---

**计划完成！** 🎉

