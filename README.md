# Calculator Application

This project is a command line calculator built in Python using object oriented programming and a modular design. The application runs as a REPL (Read–Eval–Print Loop), allowing users to continuously perform arithmetic operations until they choose to exit. The calculator supports addition, subtraction, multiplication, and division, including safe handling of division by zero errors. It also includes helpful commands such as history, help, and exit to improve the user experience.

To set up the project, create and activate a virtual environment using python3 -m venv .venv followed by source .venv/bin/activate. Then install the required dependencies with pip install pytest pytest-cov coverage. The application can be started from the project root using python main.py, and commands should follow the format <operation> <num1> <num2>, for example add 2 3.

Unit tests are written using pytest and can be executed with the pytest command.The project is configured with GitHub Actions to automatically run tests and enforce 100% test coverage on every push, ensuring code quality and reliability.

