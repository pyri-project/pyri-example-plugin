"""An example user module shipped in a package.

A user module is a Python file that gives procedures sandbox functions (with optional Blockly blocks) and
procedures. It can be stored in the variable storage (device "user_module", edited in VS Code), or shipped in a
package like this one, declared with an entry point in the group "pyri.user_modules" (see pyproject.toml):

    [project.entry-points."pyri.user_modules"]
    example_cell = "pyri_example_plugin.example_user_module"

The entry point's name is the module's name. Procedures call its procedures as example_cell.greet(...) and its sandbox
functions by name, and execute_procedure runs "example_cell.greet". Other user modules import it with
``from pyri_user_modules import example_cell``.
"""

from pyri.user_module import blockly_category, procedure, sandbox_function
from pyri.sandbox_functions.sandbox_functions import proc_result_set

blockly_category("Example Cell", 160)


@sandbox_function(
    category="Example Cell",
    fields=("NAME",),
    blockly={
        "type": "example_cell_greeting",
        "message0": "greeting for %1",
        "args0": [{"type": "field_input", "name": "NAME", "text": "robot"}],
        "output": None,
        "colour": 160,
        "tooltip": "A greeting text",
    },
)
def example_cell_greeting(name: str):
    """Return a greeting for name"""
    return f"Hello, {name}!"


@procedure
def greet(name: str = "world", times: int = 1):
    """Print the greeting a number of times. The result is NOBODY when the name is empty. The default values let it
    run without arguments, as it does from the procedure list or as a program step."""
    if not name:
        proc_result_set("NOBODY")
        return
    for _ in range(times):
        print(example_cell_greeting(name))
