from __future__ import annotations
import argparse, sys
from rich.console import Console
from . import parse, compile, run

def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser()
    p.add_argument("file", help="*.ry DSL program")
    p.add_argument("-O0", action="store_true", help="disable dce pass")
    p.add_argument("--bytecode", action="store_true",
                   help="emit Python bytecode and execute it")
    args = p.parse_args(argv)

    src = open(args.file).read()
    mod_or_code = compile(src, optimise=not args.O0,
                          to_bytecode=args.bytecode)

    con = Console()
    if not args.bytecode:
        con.rule("[bold yellow]SSA IR")
        con.print(mod_or_code)

        con.rule("[bold cyan]Run on VM")
        run(mod_or_code)
    else:
        exec(mod_or_code, {})
        con.print("[green]✓ bytecode executed")


if __name__ == "__main__":
    main()