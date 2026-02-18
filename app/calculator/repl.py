from __future__ import annotations
from dataclasses import dataclass, field
from typing import Callable, List

from app.calculation import Calculation, CalculationFactory


HELP_TEXT = """Simple Calculator
Format: <operation> <num1> <num2>

Operations:
  add, subtract, multiply, divide

Commands:
  help      Show this help
  history   Show calculations performed this session
  exit      Quit
"""


def parse_float(text: str) -> float:
    try:
        return float(text)
    except ValueError as e:
        raise ValueError("Numbers must be valid.") from e


@dataclass
class CalculatorREPL:
    input_fn: Callable[[str], str] = input
    output_fn: Callable[[str], None] = print
    history: List[Calculation] = field(default_factory=list)

    def run(self) -> None:
        self.output_fn("Simple Calculator")
        self.output_fn("Format: <operation> <num1> <num2>")
        self.output_fn("Type 'exit' to quit.\n")

        while True:
            user_input = self.input_fn("> ").strip()
            cmd = user_input.lower()

            if cmd == "exit":
                self.output_fn("Goodbye!")
                return

            if cmd == "help":
                self.output_fn(HELP_TEXT)
                continue

            if cmd == "history":
                self._print_history()
                continue

            parts = cmd.split()
            if len(parts) != 3:
                self.output_fn("Format: <operation> <num1> <num2>")
                continue

            op, a_txt, b_txt = parts

            try:
                a = parse_float(a_txt)
                b = parse_float(b_txt)
                calc = CalculationFactory.create(op, a, b)
                result = calc.result()
                self.history.append(calc)
                self.output_fn(f"Result: {result}")
            except Exception as e:
                self.output_fn(str(e))

    def _print_history(self) -> None:
        if not self.history:
            self.output_fn("History is empty.")
            return
        for i, calc in enumerate(self.history, start=1):
            self.output_fn(f"{i}. {calc}")
