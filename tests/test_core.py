import tempfile
from pathlib import Path

import pytest

from folder_structure_print.core import TreeNode, format_tree, scan_directory


def test_treenode_creation():
    node = TreeNode(name="test.py", is_dir=False)
    assert node.name == "test.py"
    assert node.is_dir is False
    assert node.children == []


def test_scan_directory_empty():
    with tempfile.TemporaryDirectory() as tmpdir:
        result = scan_directory(Path(tmpdir))
        assert result.is_dir is True
        assert result.children == []


def test_scan_directory_with_files_and_subdirs():
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        (root / "file1.txt").touch()
        child_dir = root / "subdir"
        child_dir.mkdir()
        (child_dir / "nested.txt").touch()

        result = scan_directory(root)
        names = [child.name for child in result.children]
        assert "subdir" in names
        assert "file1.txt" in names


def test_scan_directory_respects_ignore_patterns():
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        (root / "keep.py").touch()
        (root / "ignore.pyc").touch()
        result = scan_directory(root, ignore_patterns=["*.pyc"])
        names = [child.name for child in result.children]
        assert "keep.py" in names
        assert "ignore.pyc" not in names


def test_scan_directory_respects_max_depth():
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        level1 = root / "level1"
        level1.mkdir()
        level2 = level1 / "level2"
        level2.mkdir()
        (level2 / "deep.txt").touch()

        result = scan_directory(root, max_depth=1)
        assert len(result.children) == 1
        assert result.children[0].name == "level1"
        assert result.children[0].children == []


def test_format_tree_routes_to_tree_and_indent():
    node = TreeNode(
        name="src", is_dir=True, children=[TreeNode(name="a.py", is_dir=False)]
    )
    assert "a.py" in format_tree(node, "tree")
    assert "  a.py" in format_tree(node, "indent")


def test_format_tree_invalid_format():
    with pytest.raises(ValueError):
        format_tree(TreeNode(name="src", is_dir=True), "invalid")
