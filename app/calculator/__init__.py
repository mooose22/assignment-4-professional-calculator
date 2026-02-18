from typing import Callable
from .repl import CalculatorREPL

def calculator(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    CalculatorREPL(input_fn=input_fn, output_fn=output_fn).run()

__all__ = ["CalculatorREPL", "calculator"]

