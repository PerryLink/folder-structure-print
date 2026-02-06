"""CLI 命令行接口模块。"""

import argparse
import sys
from pathlib import Path

from rich.console import Console

from . import __version__
from .core import format_tree, scan_directory
from .utils import get_default_ignore_patterns

console = Console()


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="folder-structure-print",
        description="生成项目目录结构的文本表示",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument(
        "path", nargs="?", default=".", help="要扫描的目录路径（默认：当前目录）"
    )
    parser.add_argument(
        "--format",
        "-f",
        choices=["tree", "indent"],
        default="tree",
        help="输出格式：tree（ASCII字符）或 indent（缩进）",
    )
    parser.add_argument("--output", "-o", help="输出文件路径（默认：打印到终端）")
    parser.add_argument(
        "--max-depth", "-d", type=int, help="最大遍历深度（默认：无限制）"
    )
    parser.add_argument(
        "--ignore",
        "-i",
        action="append",
        dest="ignore_patterns",
        help="额外的忽略模式（可多次使用）",
    )
    parser.add_argument("--show-hidden", action="store_true", help="显示隐藏文件")
    return parser


def main() -> None:
    parser = create_parser()
    args = parser.parse_args()

    target_path = Path(args.path).resolve()
    if not target_path.exists():
        console.print(f"[red]Error:[/red] 路径不存在: {target_path}")
        raise SystemExit(1)
    if not target_path.is_dir():
        console.print(f"[red]Error:[/red] 路径不是目录: {target_path}")
        raise SystemExit(1)

    ignore_patterns = get_default_ignore_patterns()
    if args.ignore_patterns:
        ignore_patterns.extend(args.ignore_patterns)

    tree = scan_directory(
        target_path,
        max_depth=args.max_depth,
        ignore_patterns=ignore_patterns,
        show_hidden=args.show_hidden,
    )
    output = format_tree(tree, args.format)

    if args.output:
        try:
            Path(args.output).write_text(output, encoding="utf-8")
        except OSError as exc:
            console.print(f"[red]Error:[/red] 无法写入文件: {args.output} ({exc})")
            raise SystemExit(1) from exc
        console.print(f"[green]已写入:[/green] {args.output}")
        return

    console.print(output, markup=False, highlight=False, soft_wrap=True)


if __name__ == "__main__":
    main()
