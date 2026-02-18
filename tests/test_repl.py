from app.calculator.repl import CalculatorREPL


def run_calc(inputs):
    it = iter(inputs)
    outputs = []

    CalculatorREPL(
        input_fn=lambda _prompt="": next(it),
        output_fn=lambda msg: outputs.append(msg),
    ).run()

    return "\n".join(outputs)


def test_repl_add():
    out = run_calc(["add 2 3", "exit"])
    assert "Result:" in out
    assert "5" in out
    assert "Goodbye!" in out


def test_repl_invalid_format():
    out = run_calc(["add 5", "exit"])
    assert "Format: <operation> <num1> <num2>" in out


def test_repl_invalid_numbers():
    out = run_calc(["add two three", "exit"])
    assert "Numbers must be valid." in out


def test_repl_unknown_operation():
    out = run_calc(["modulus 5 3", "exit"])
    assert "Unknown operation" in out


def test_repl_divide_by_zero():
    out = run_calc(["divide 5 0", "exit"])
    assert "cannot divide by zero" in out.lower()


def test_repl_history():
    out = run_calc(["add 2 3", "history", "exit"])
    assert "1." in out
    assert "add" in out.lower()


def test_repl_help():
    out = run_calc(["help", "exit"])
    assert "Format:" in out
    assert "history" in out.lower()

def test_repl_history_empty():
    out = run_calc(["history", "exit"])
    assert "History is empty." in out