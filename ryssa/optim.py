"""
A single optimisation pass – dead-code elimination – just enough to prove
we understand SSA transforms.  Walks each block backwards and removes
instructions whose results are never used.
"""
from __future__ import annotations
from .ir import IRModule, Instr

def dce(mod: IRModule) -> None:
    for fn in mod.funcs.values():
        live: set[str] = set()
        for blk in fn.blocks:
            # reverse walk
            for ins in blk.instrs[::-1]:
                if ins.result and ins.result.name not in live:
                    blk.instrs.remove(ins)
                else:
                    live.difference_update(a.name for a in ins.args)
                    if ins.result:
                        live.add(ins.result.name)