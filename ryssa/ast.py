from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Self, Iterable, Sequence, Protocol

# --- AST node definitions ------------------------------------------------- #

@dataclass(slots=True)
class Expr:
    """Base class – defines the visitor protocol."""
    def accept(self, v: "Visitor") -> None:  # noqa: D401
        raise NotImplementedError


@dataclass(slots=True)
class Pulse(Expr):
    """pulse q0 duration=50ns amplitude=0.3"""
    qubit: str
    duration_ns: int
    amp: float

    def accept(self, v: "Visitor") -> None:  # type: ignore[override]
        v.visit_pulse(self)


@dataclass(slots=True)
class Gate(Expr):
    """gate CNOT q0 q1"""
    name: str
    targets: Sequence[str]

    def accept(self, v: "Visitor") -> None:  # type: ignore[override]
        v.visit_gate(self)


@dataclass(slots=True)
class Program(Expr):
    body: List[Expr] = field(default_factory=list)

    def accept(self, v: "Visitor") -> None:  # type: ignore[override]
        v.visit_program(self)


# --- visitor interface (structural subtyping) ----------------------------- #

class Visitor(Protocol):
    def visit_program(self, node: Program) -> None: ...  # noqa: D401
    def visit_gate(self, node: Gate) -> None: ...
    def visit_pulse(self, node: Pulse) -> None: ...


# --- super-tiny hand-rolled parser --------------------------------------- #

def parse(text: str) -> Program:
    """
    Very small line-oriented parser – good enough for interview demo.
    """
    prog = Program()
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        words = line.split()
        match words[0]:
            case "gate":
                prog.body.append(Gate(words[1], words[2:]))
            case "pulse":
                _, qubit, dur, amp = words
                prog.body.append(Pulse(qubit,
                                       int(dur.removesuffix("ns")),
                                       float(amp)))
            case bad:
                raise SyntaxError(f"line {lineno}: unknown token {bad!r}")
    return prog