from functools import wraps
from shutil import get_terminal_size
from os import name, system
from typing import Literal

from errors import TDL_InvalidInputError, BaseAppException
from ui_ressources import ActionCode, MessageType, MESSAGES

class InputHandler:
    def __init__(self):
        self._input = ""

    def _get_input(self, prompt: str = ""):
        self._input = input(prompt)

    def _evaluate_action_input(self):
        if not self._input.isdigit():
            raise TDL_InvalidInputError("Invalid input. Please tap a number that retrieves an avaible action in the menu.")
        
        formatted_input = int( self._input.strip() )

        self._input = formatted_input

    def _evaluate_prompt_input(self):
        if self._input.isdigit():
            raise TDL_InvalidInputError(f"input must be a string. Given an int [{self._input}]")

        formated_input = self._input.strip()

        if len(formated_input) < 4 or len(formated_input) > 100:
            raise TDL_InvalidInputError(f"input length must be between 4 and 20 char. Given: [{len(formated_input)}]")

        self._input = formated_input

    def get_user_input(self, prompt= "", validate_only = False, is_action_code= False) -> str | int | None:
        if validate_only:
            self._get_input("Tap 'Enter' to continue.")
            return

        if is_action_code:
            self._get_input(prompt)
            self._evaluate_action_input()

        else:
            self._get_input(prompt)
            self._evaluate_prompt_input()

        return self._input

class OutPutHandler:
    def __init__(self):
        pass

    def print_prompt(self, code: ActionCode, index: int = 0):
        message_tuple = MESSAGES[MessageType.PROMPT][code]

        print(message_tuple[index])

    def print_success(self, action_code: ActionCode, returned_values: str | tuple[str]):
        success_message = MESSAGES[MessageType.SUCCESS][action_code]

        if success_message is None:
            self.print_listed_items(action_code, returned_values)
            return

        if isinstance(returned_values, tuple):
            print(success_message.format(*returned_values))

        else:
            print(success_message.format(returned_values))

    def print_listed_items(self, action_code: Literal[ActionCode.SHOW_COLLECTIONS, ActionCode.SHOW_TASKS], items: tuple[str]):
        items_type = "collection" if action_code == ActionCode.SHOW_COLLECTIONS else "task"

        print(f"{items_type.capitalize()}:")
        
        for i, item in enumerate(items, start=1):
            print(f"{i}- {item}")

    def print_app_header(self):
        print("To Do List Application".center(get_terminal_size().columns, "="))

    def print_app_menu(self):
        #en vrai c'est chatGPT qui a généré le print flem de tester le menu et de le paufiner je ne suis pas un graphic designer!
        print("""
================ COLLECTION MANAGEMENT ================

    [1] Switch to a collection
    [2] Create a collection
    [3] Show all collections
    [4] Rename a collection
    [5] Delete a collection
    [6] Clear current collection

================= TASK MANAGEMENT =======================

    [7] Create a task
    [8] Show all tasks
    [9] Update task properties
    [10] Update task status
    [11] Delete a task

==================== APPLICATION =======================

    [12] Exit application

========================================================
""")

    def print_error(self, error):
        print(f"[ERROR] {error}")


def handle_app_errors(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            _ = func(*args, **kwargs)

            return _

        except BaseAppException as error_feedback:
            app_instance = args[0]
            app_instance.output_handler.print_error(error_feedback)
            app_instance.input_handler.get_user_input(validate_only= True)
            clear_terminal()
            return

    return wrapper

def clear_terminal():
    if name == "nt":
        system("cls")
    elif name == "posix":
        system("clear")
