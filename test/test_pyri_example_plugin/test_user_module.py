from pyri.sandbox.user_modules import UserModuleRegistry
from pyri.sandbox_context import PyriSandboxContext, PyriSandboxContextScope


def test_example_user_module():
    printed = []
    with UserModuleRegistry({}, wheel_modules={"example_cell": "pyri_example_plugin.example_user_module"}) as reg:
        reg.load_all()
        assert reg.diagnostics == []
        assert reg.sandbox_functions["example_cell_greeting"]("cell") == "Hello, cell!"
        assert "example_cell_greeting" in reg.blockly_blocks()
        greet = reg.get_procedure("example_cell.greet")
        with PyriSandboxContextScope(None, None, printed.append, None, procedure_name="main"):
            greet.func("arm", 2)
            greet.func("", 1)
            assert PyriSandboxContext.proc_last_result == "NOBODY"
            greet.func()
        assert greet.required_count == 0
    assert printed == ["Hello, arm!", "Hello, arm!", "Hello, world!"]
