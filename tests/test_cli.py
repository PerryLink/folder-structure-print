import sys
from pathlib import Path

import pytest

from folder_structure_print.cli import main


def test_cli_help(capsys, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["folder-structure-print", "--help"])
    with pytest.raises(SystemExit) as exc_info:
        main()
    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert "usage:" in captured.out.lower()


def test_cli_nonexistent_path(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["folder-structure-print", "not-exists-path"])
    with pytest.raises(SystemExit) as exc_info:
        main()
    assert exc_info.value.code == 1


def test_cli_output_file(tmp_path, monkeypatch):
    project_dir = tmp_path / "project"
    project_dir.mkdir()
    (project_dir / "main.py").touch()
    output_file = tmp_path / "out.txt"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "folder-structure-print",
            str(project_dir),
            "--output",
            str(output_file),
        ],
    )

    main()
    assert output_file.exists()
    assert "main.py" in output_file.read_text(encoding="utf-8")


def test_cli_prints_bracket_names_and_nested_tree(tmp_path, monkeypatch, capsys):
    project_dir = tmp_path / "project"
    bracket_dir = project_dir / "[id]"
    bracket_dir.mkdir(parents=True)
    (bracket_dir / "page.tsx").touch()
    monkeypatch.setattr(sys, "argv", ["folder-structure-print", str(project_dir)])

    main()

    output = capsys.readouterr().out
    assert "└── [id]/" in output
    assert "    └── page.tsx" in output


def test_cli_reports_output_write_error(tmp_path, monkeypatch, capsys):
    project_dir = tmp_path / "project"
    project_dir.mkdir()
    (project_dir / "main.py").touch()
    output_dir = tmp_path / "output-dir"
    output_dir.mkdir()
    monkeypatch.setattr(
        sys,
        "argv",
        ["folder-structure-print", str(project_dir), "--output", str(output_dir)],
    )

    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 1
    assert "无法写入文件" in capsys.readouterr().out
