# tests/test_compile.py
from ryssa import compile

SRC = """
# Bell state on q0 q1
gate H q0
gate CNOT q0 q1
"""

def test_compiles():                                    # noqa: D103
    mod = compile(SRC, optimise=False)
    assert "H" in str(mod) and "CNOT" in str(mod)

# tests/test_vm.py
from ryssa import compile, run

def test_vm_runs(capsys):
    mod = compile("pulse q0 50ns 0.3", optimise=False)
    run(mod)
    # real check would poke state; just ensure no exception