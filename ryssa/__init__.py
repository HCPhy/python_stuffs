"""
ryssa – Rydberg-SSA: a teaching compiler that turns a pulse-level DSL
into Static-Single-Assignment IR and runs it either on a Python VM or as
real CPython bytecode.

© 2025 Hanchen Liu – MIT License
"""
__all__ = ["parse", "compile", "run", "IRModule"]

from .ast import parse
from .ssa import to_ssa, IRModule
from .optim import dce
from .vm import run  # high-level convenience
from .bytegen import as_codeobj


def compile(src: str, optimise: bool = True, *, to_bytecode: bool = False):
    """Full pipeline: DSL -> SSA -> (opt) -> VM program or CodeType object."""
    mod = to_ssa(parse(src))
    if optimise:
        dce(mod)
    return as_codeobj(mod) if to_bytecode else mod