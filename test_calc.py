import sys
from pathlib import Path
import pytest
from unittest.mock import MagicMock, patch

# PATH SETUP — MUST COME IMMEDIATELY AFTER STANDARD IMPORTS
# This ensures project modules can be imported below

REPO_ROOT = Path(__file__).parent.parent.parent / f"Calculator"
# PROJECT_ROOT = Path(f"cloned_repo_cache/Calculator")
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent / "Calculator"
sys.path.insert(0, str(PROJECT_ROOT))

# NOW ADD PROJECT-SPECIFIC IMPORTS
# Example:
# from utils.authenticator import Authenticator
# from pages.devices_clients_page import DevicesClientsPage
with patch('tkinter.Tk') as mock_tk:
    from calc import Calculator
    import tkinter as tk

# PATCHING RULES - FOLLOW EXACTLY:

# - When using @patch, ALWAYS patch standard library modules correctly:
#   • For json.dump/dumps → use @patch("json.dumps") or @patch("json.dump")
#   • For os.getcwd, os.makedirs → @patch("os.getcwd"), @patch("os.makedirs")
#   • For open() → use @patch("builtins.open")

# - NEVER patch as 'utils.mock_dynamic_data.json' or similar
# - NEVER patch your own module for standard library calls unless it explicitly re-exports them

# Correct examples:
# @patch("json.dump")
# @patch("os.makedirs")
# @patch("builtins.open")

# Wrong:
# @patch("utils.mock_dynamic_data.json")
# @patch("utils.mock_dynamic_data.open")

# PATCHING EXAMPLES FOR THIS MODULE:
# - To mock json.dump: @patch("json.dump")
# - To mock file writing: @patch("builtins.open")
# - To mock os.makedirs: @patch("os.makedirs")
# - Never use @patch("utils.mock_dynamic_data.json")

# Synthetic Data for the purpose of application workflow testing has been provided under the filename (mock_dynamic_data) located in this location below.
# f"Synthetic Data is provided at {./icotera/utils/mock_dynamic_data.py}"


# NOW GENERATE HIGH-QUALITY TESTS:

# NOW GENERATE HIGH-QUALITY TESTS:

# - Generate tests strictly based on the enumerated methods and attributes
#   discovered in the INTERNAL REASONING STEP.
# - If the class contains only __init__ and attribute assignments:
#   • test successful construction
#   • test correct attribute assignment
#   • verify dependency calls inside __init__
# - If the class defines additional public methods:
#   • generate tests ONLY for those methods
# - NEVER generate tests for methods, behaviors, or dependencies
#   not explicitly present in the code context.
# - Remember: STRICTLY adhere to the CONSTRUCTOR SIGNATURE LOCK and SCOPE COLLAPSE RULE.
# - Remember to FOLLOW THE
# - Prefer simple function-style tests for modules with free functions; use Test<ClassName> when a class exists.
# - Use the exact class/function names found in the code context. Do not invent names.
# - Include real assertions in every test (no empty bodies).
# - Start tests with sensible imports and a small PATH setup block to import project modules using Calculator and cloned_repo_cache/Calculator.
# - Avoid opening GUIs during tests. Patch GUI frameworks by default (e.g. patch('tkinter.Tk')) when tkinter or similar appears in the context.
# - Mock I/O, network, LLM or external services with unittest.mock (patch, MagicMock).
# - For arithmetic / business rules described in spec (e.g., integer-only addition), generate tests that enforce the rule and also include a small complementary test that demonstrates current behavior if it differs.
# - For division by zero or other error cases, assert pytest.raises(...) or check for the string "Error" when evaluate() style functions return that value.
# - Test edge cases: invalid input types, empty input, multiple decimals, leading zeros, and numeric limits where applicable.
# - Keep tests focused on logic; avoid full GUI automation. For GUI code, prefer mocking parent/root and asserting widget creation/config calls.
# - Name output test file as test_<module_name>.py (handled by the caller).


@pytest.fixture
def calculator():
    """Fixture to create a Calculator instance with a mocked Tkinter environment."""
    with patch('calc.tk') as mock_tk_module:
        # Mock the main Tk window and other Tk components
        mock_tk_module.Tk.return_value = MagicMock()
        mock_tk_module.Frame.return_value = MagicMock()
        mock_tk_module.Label.return_value = MagicMock()
        mock_tk_module.Button.return_value = MagicMock()
        
        calc = Calculator()
        # Mock the labels to test update methods
        calc.label = MagicMock()
        calc.total_label = MagicMock()
        yield calc


class TestCalculator:
    def test_constructor(self, calculator):
        assert isinstance(calculator, Calculator)
        assert calculator.window.geometry.call_args[0][0] == "375x667"
        calculator.window.title.assert_called_with("Calculator")
        assert calculator.total_expression == ""
        assert calculator.current_expression == ""
        assert calculator.display_frame is not None
        assert calculator.buttons_frame is not None
        assert calculator.total_label is not None
        assert calculator.label is not None

    def test_add_to_expression(self, calculator):
        calculator.add_to_expression(5)
        assert calculator.current_expression == "5"
        calculator.add_to_expression(7)
        assert calculator.current_expression == "57"
        calculator.label.config.assert_called_with(text="57")

    def test_append_operator(self, calculator):
        calculator.current_expression = "123"
        calculator.append_operator("+")
        assert calculator.total_expression == "123+"
        assert calculator.current_expression == ""
        calculator.total_label.config.assert_called_with(text="123 + ")
        calculator.label.config.assert_called_with(text="")

    def test_clear(self, calculator):
        calculator.current_expression = "123"
        calculator.total_expression = "456+"
        calculator.clear()
        assert calculator.current_expression == ""
        assert calculator.total_expression == ""
        calculator.label.config.assert_called_with(text="")
        calculator.total_label.config.assert_called_with(text="")

    def test_evaluate_simple_expression(self, calculator):
        calculator.total_expression = "10+"
        calculator.current_expression = "5"
        calculator.evaluate()
        assert calculator.current_expression == "15.0"
        assert calculator.total_expression == ""
        calculator.label.config.assert_called_with(text="15.0")

    def test_evaluate_division_by_zero(self, calculator):
        calculator.total_expression = "10/"
        calculator.current_expression = "0"
        calculator.evaluate()
        assert calculator.current_expression == "Error"
        assert calculator.total_expression == ""
        calculator.label.config.assert_called_with(text="Error")

    def test_evaluate_invalid_expression(self, calculator):
        calculator.total_expression = "5++"
        calculator.current_expression = "2"
        calculator.evaluate()
        assert calculator.current_expression == "Error"
        calculator.label.config.assert_called_with(text="Error")

    def test_square(self, calculator):
        calculator.current_expression = "5"
        calculator.square()
        assert calculator.current_expression == "25"
        calculator.label.config.assert_called_with(text="25")

    def test_square_negative_number(self, calculator):
        calculator.current_expression = "-4"
        calculator.square()
        assert calculator.current_expression == "16"

    def test_sqrt(self, calculator):
        calculator.current_expression = "16"
        calculator.sqrt()
        assert calculator.current_expression == "4.0"
        calculator.label.config.assert_called_with(text="4.0")

    def test_sqrt_error_on_negative(self, calculator):
        calculator.current_expression = "-4"
        # The complex number result from eval would be (1.22e-16+2j), we check if "j" is in it
        calculator.sqrt()
        assert "j" in calculator.current_expression
        
    def test_update_label(self, calculator):
        calculator.current_expression = "12345"
        calculator.update_label()
        calculator.label.config.assert_called_with(text="12345")

    def test_update_label_truncates(self, calculator):
        calculator.current_expression = "1234567890123"
        calculator.update_label()
        calculator.label.config.assert_called_with(text="12345678901")

    def test_update_total_label(self, calculator):
        calculator.total_expression = "10*5-"
        calculator.update_total_label()
        calculator.total_label.config.assert_called_with(text="10 \u00D7 5 - ")
    
    @patch('calc.tk.Button')
    def test_create_clear_button(self, mock_button, calculator):
        calculator.buttons_frame = MagicMock()
        calculator.create_clear_button()
        mock_button.assert_called_once()
        args, kwargs = mock_button.call_args
        assert kwargs["text"] == "C"
        assert kwargs["command"] == calculator.clear
        mock_button.return_value.grid.assert_called_with(row=0, column=1, sticky=tk.NSEW)

    @patch('calc.tk.Button')
    def test_create_equals_button(self, mock_button, calculator):
        calculator.buttons_frame = MagicMock()
        calculator.create_equals_button()
        mock_button.assert_called_once()
        args, kwargs = mock_button.call_args
        assert kwargs["text"] == "="
        assert kwargs["command"] == calculator.evaluate
        mock_button.return_value.grid.assert_called_with(row=4, column=3, columnspan=2, sticky=tk.NSEW)

    @patch('calc.tk.Button')
    def test_create_digit_buttons(self, mock_button, calculator):
        calculator.buttons_frame = MagicMock()
        calculator.create_digit_buttons()
        # Test that buttons are created for all digits
        assert mock_button.call_count == len(calculator.digits)
        
        # Check one specific call, e.g., for digit '9'
        digit_9_grid = calculator.digits[9]
        found_call = False
        for call in mock_button.call_args_list:
            args, kwargs = call
            if kwargs.get("text") == "9":
                found_call = True
                # Cannot directly inspect lambda, so we just check it exists
                assert "command" in kwargs
                mock_button.return_value.grid.assert_any_call(row=digit_9_grid[0], column=digit_9_grid[1], sticky=tk.NSEW)
        assert found_call, "Button for digit 9 was not created"

    @patch('calc.tk.Button')
    def test_create_operator_buttons(self, mock_button, calculator):
        calculator.buttons_frame = MagicMock()
        calculator.create_operator_buttons()
        assert mock_button.call_count == len(calculator.operations)

        # Check the '+' operator button
        symbol = calculator.operations['+']
        found_call = False
        for call in mock_button.call_args_list:
            args, kwargs = call
            if kwargs.get("text") == symbol:
                found_call = True
                assert "command" in kwargs
                # Last button should be '+' at row 3 (i starts at 0)
                mock_button.return_value.grid.assert_any_call(row=3, column=4, sticky=tk.NSEW)
        assert found_call, "Button for '+' operator was not created"

    def test_bind_keys(self, calculator):
        mock_window = MagicMock()
        calculator.window = mock_window
        calculator.bind_keys()
        
        # Check if bind was called for <Return>
        mock_window.bind.assert_any_call("<Return>", pytest.approx(object()))

        # Check if bind was called for a digit
        mock_window.bind.assert_any_call("7", pytest.approx(object()))
        
        # Check if bind was called for an operator
        mock_window.bind.assert_any_call("*", pytest.approx(object()))

        assert mock_window.bind.call_count == 1 + len(calculator.digits) + len(calculator.operations)

    def test_chain_operations(self, calculator):
        # 12 + 8
        calculator.add_to_expression("12")
        calculator.append_operator("+")
        calculator.add_to_expression("8")
        calculator.evaluate()
        assert calculator.current_expression == "20.0"
        assert calculator.total_expression == ""

        # * 2
        calculator.append_operator("*")
        assert calculator.total_expression == "20.0*"
        calculator.add_to_expression("2")
        calculator.evaluate()
        assert calculator.current_expression == "40.0"
        assert calculator.total_expression == ""