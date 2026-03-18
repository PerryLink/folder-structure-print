from pathlib import Path

from folder_structure_print.core import TreeNode
from folder_structure_print.utils import (
    format_tree_ascii,
    format_tree_indent,
    get_default_ignore_patterns,
    should_ignore,
)


def test_get_default_ignore_patterns_contains_common_patterns():
    patterns = get_default_ignore_patterns()
    assert ".git" in patterns
    assert "__pycache__" in patterns
    assert "node_modules" in patterns


def test_should_ignore_exact_match():
    assert should_ignore(Path(".git"), [".git", "*.pyc"]) is True


def test_should_ignore_wildcard_match():
    assert should_ignore(Path("test.pyc"), ["*.pyc"]) is True


def test_should_ignore_no_match():
    assert should_ignore(Path("main.py"), [".git", "*.pyc"]) is False


def test_format_tree_ascii_directory_with_files():
    parent = TreeNode(
        name="src",
        is_dir=True,
        children=[
            TreeNode(name="a.py", is_dir=False),
            TreeNode(name="b.py", is_dir=False),
        ],
    )
    result = format_tree_ascii(parent)
    assert "src/" in result
    assert "a.py" in result
    assert "b.py" in result


def test_format_tree_ascii_keeps_nested_indentation():
    root = TreeNode(
        name="root",
        is_dir=True,
        children=[
            TreeNode(
                name="a",
                is_dir=True,
                children=[
                    TreeNode(name="x", is_dir=True, children=[TreeNode("f", False)])
                ],
            ),
            TreeNode(name="b", is_dir=True, children=[TreeNode("z", False)]),
            TreeNode(name="c.py", is_dir=False),
        ],
    )

    assert format_tree_ascii(root) == (
        "root/\n"
        "├── a/\n"
        "│   └── x/\n"
        "│       └── f\n"
        "├── b/\n"
        "│   └── z\n"
        "└── c.py"
    )


def test_format_tree_indent_directory_with_files():
    parent = TreeNode(
        name="src",
        is_dir=True,
        children=[
            TreeNode(name="a.py", is_dir=False),
            TreeNode(name="b.py", is_dir=False),
        ],
    )
    result = format_tree_indent(parent)
    assert result.splitlines()[0] == "src/"
    assert "  a.py" in result
    assert "  b.py" in result
