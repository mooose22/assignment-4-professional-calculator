from app.calculator import calculator


def test_calculator_entrypoint_runs_and_exits():
    inputs = iter(["exit"])
    outputs = []

    calculator(
        input_fn=lambda _prompt="": next(inputs),
        output_fn=lambda msg: outputs.append(msg),
    )

    assert "Goodbye!" in outputs
