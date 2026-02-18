from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Type

from app.operation import Add, Subtract, Multiply, Divide, Operation


@dataclass(frozen=True)
class Calculation:
    operation: Operation
    a: float
    b: float

    def result(self) -> float:
        return self.operation.apply(self.a, self.b)

    def __str__(self) -> str:
        return f"{self.operation.name} {self.a} {self.b} = {self.result()}"


class CalculationFactory:
    _registry: Dict[str, Type[Operation]] = {
        "add": Add,
        "subtract": Subtract,
        "multiply": Multiply,
        "divide": Divide,
    }

    @classmethod
    def supported(cls) -> list[str]:
        return sorted(cls._registry.keys())

    @classmethod
    def create(cls, op_name: str, a: float, b: float) -> Calculation:
        if op_name not in cls._registry:
            raise ValueError(
                f"Unknown operation '{op_name}'. Supported: {', '.join(cls.supported())}"
            )
        return Calculation(operation=cls._registry[op_name](), a=a, b=b)
