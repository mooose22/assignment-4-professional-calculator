import pytest
from app.operation import Add, Subtract, Multiply, Divide

@pytest.mark.parametrize(
    "op,a,b,expected",
    [
        (Add(), 2, 3, 5),
        (Subtract(), 5, 2, 3),
        (Multiply(), 4, 5, 20),
        (Divide(), 10, 2, 5),
    ],
)
def test_operations(op, a, b, expected):
    assert op.apply(a, b) == expected

def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError) as exc:
        Divide().apply(5, 0)
    assert "cannot divide by zero" in str(exc.value).lower()
