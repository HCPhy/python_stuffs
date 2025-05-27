"""
A *very* small stackless interpreter for our IR.
Only supports two opcodes so far – enough for demo & unit tests.
"""
from __future__ import annotations
from typing import Dict, List
from .ir import IRModule, Instr

def run(mod: IRModule) -> None:
    state: Dict[str, Dict[str, float]] = {}  # {'q0': {'amp':0.3}}
    main = mod.funcs["main"]
    for ins in main.entry().instrs:
        _exec(ins, state)


def _exec(ins: Instr, st):
    match ins.op:
        case "PULSE":
            qubit = ins.args[0].name
            st.setdefault(qubit, {})["last_pulse"] = ins.result
        case "CNOT":
            pass  # TODO
        case other:
            raise NotImplementedError(other)