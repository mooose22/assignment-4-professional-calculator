import pytest
from app.calculation import CalculationFactory

def test_factory_supported_sorted():
    assert CalculationFactory.supported() == ["add", "divide", "multiply", "subtract"]

@pytest.mark.parametrize(
    "op,a,b,expected",
    [
        ("add", 2, 3, 5),
        ("subtract", 5, 2, 3),
        ("multiply", 4, 5, 20),
        ("divide", 10, 2, 5),
    ],
)
def test_factory_create_and_result(op, a, b, expected):
    calc = CalculationFactory.create(op, a, b)
    assert calc.result() == expected
    assert op in str(calc)

def test_factory_unknown_op():
    with pytest.raises(ValueError) as exc:
        CalculationFactory.create("modulus", 1, 2)
    assert "unknown operation" in str(exc.value).lower()
