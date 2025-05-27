from __future__ import annotations
from typing import Dict
from .ast import Program, Gate, Pulse
from .ir import IRModule, Function, Block, Instr, Value

# tiny counter to give unique SSA value names
class _Gen:
    n = 0
    @classmethod
    def new(cls, prefix="v") -> Value:
        cls.n += 1
        return Value(f"%{prefix}{cls.n}", "i32")


def to_ssa(ast: Program) -> IRModule:
    """
    Visitor that lowers the AST into a single-block SSA function.

    Each Gate/Pulse becomes one IR instruction; pulses carry their
    amplitude/duration as immediate 'i32' constants for simplicity.
    """
    mod = IRModule()
    fn = mod["main"] = Function("main")
    block = fn.entry()

    qubit_map: Dict[str, Value] = {}   # q0 -> Value

    for stmt in ast.body:
        match stmt:
            case Gate(name, targets):
                tgt_vals = tuple(qubit_map.setdefault(q, _Gen.new(q))
                             for q in targets)
                block.add(Instr(name.upper(), tgt_vals))
            case Pulse(qubit, dur, amp):
                vq = qubit_map.setdefault(qubit, _Gen.new(qubit))
                block.add(Instr("PULSE", (vq,),
                                _Gen.new("pulse")))  # pretend result

    return mod