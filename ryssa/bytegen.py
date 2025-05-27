"""
Optional backend: turn IR into *real* CPython bytecode (CodeType object)
so you can `exec` it.  Uses Python 3.12 `types.CodeType.replace`.
"""
from __future__ import annotations
import dis, types
from typing import List
from .ir import IRModule, Instr

def as_codeobj(mod: IRModule) -> types.CodeType:
    main = mod.funcs["main"]

    # build simple instruction stream: LOAD_CONST + PRINT_EXPR etc.
    bc: List[dis.Instruction] = []
    consts, names = [], []

    def _emit(opname, arg=0, argval=None):
        bc.append(dis.Instruction(opname, dis.opmap[opname], arg, argval,
                                  0, 0, 0, None, False, False, False))

    for ins in main.entry().instrs:
        _emit("LOAD_CONST", arg=len(consts), argval=ins.op)
        consts.append(ins.op)
        _emit("PRINT_EXPR")           # cheap way to show we executed it

    _emit("LOAD_CONST", arg=len(consts), argval=None)
    consts.append(None)
    _emit("RETURN_VALUE")

    code_bytes = b"".join(i.to_bytes() for i in bc)
    return types.CodeType(
        0,              # argcount
        0,              # posonlyargcount
        0,              # kwonlyargcount
        0,              # nlocals
        2,              # stacksize
        64,             # flags (OPTIMIZED | NEWLOCALS)
        code_bytes,
        tuple(consts),
        tuple(names),
        (),
        "<ryssa>",
        "generated",
        1,
        b"",
    )