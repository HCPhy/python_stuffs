from __future__ import annotations
from dataclasses import dataclass, field
from typing import Tuple, List, Dict, Optional, Self

# ---------- IR core ------------------------------------------------------- #

@dataclass(slots=True)
class Value:
    name: str
    ty: str            # keep types as simple strings for the demo

    def __repr__(self): return self.name


@dataclass(slots=True)
class Instr:
    op: str
    args: Tuple[Value, ...]
    result: Optional[Value] = None

    def __repr__(self):
        out = f"{self.op} " + ", ".join(map(str, self.args))
        return f"{self.result} = {out}" if self.result else out


@dataclass(slots=True)
class Block:
    label: str
    instrs: List[Instr] = field(default_factory=list)

    def add(self, instr: Instr) -> Instr:
        self.instrs.append(instr)
        return instr


@dataclass(slots=True)
class Function:
    name: str
    blocks: List[Block] = field(default_factory=list)

    def entry(self) -> Block:
        if not self.blocks:
            self.blocks.append(Block("entry"))
        return self.blocks[0]


@dataclass(slots=True)
class IRModule:
    funcs: Dict[str, Function] = field(default_factory=dict)

    # ↓ Python data-model hooks to make `m.funcs["main"]` ergonomic ¶
    def __getitem__(self, item): return self.funcs[item]
    def __setitem__(self, k, v): self.funcs[k] = v

    # pretty-printer
    def __str__(self) -> str:
        out = []
        for f in self.funcs.values():
            out.append(f"func {f.name}():")
            for b in f.blocks:
                out.append(f"  block %{b.label}:")
                for ins in b.instrs:
                    out.append(f"    {ins}")
        return "\n".join(out)