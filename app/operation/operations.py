from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol


class Operation(Protocol):
    name: str
    def apply(self, a: float, b: float) -> float: ...


@dataclass(frozen=True)
class Add:
    name: str = "add"
    def apply(self, a: float, b: float) -> float:
        return a + b


@dataclass(frozen=True)
class Subtract:
    name: str = "subtract"
    def apply(self, a: float, b: float) -> float:
        return a - b


@dataclass(frozen=True)
class Multiply:
    name: str = "multiply"
    def apply(self, a: float, b: float) -> float:
        return a * b


@dataclass(frozen=True)
class Divide:
    name: str = "divide"
    def apply(self, a: float, b: float) -> float:
        try:
            return a / b
        except ZeroDivisionError as e:
            raise ZeroDivisionError("Error: cannot divide by zero") from e
