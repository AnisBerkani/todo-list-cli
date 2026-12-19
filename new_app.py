from typing import Callable, Literal

from io_handler import InputHandler, OutPutHandler, handle_app_errors, clear_terminal
from ui_ressources import MessageType, ActionCode, get_tuple_length
from errors import TDL_ActionNotFoundError
from tasklist import TaskList


class App:
    def __init__(self, input_handler: InputHandler, output_handler: OutPutHandler):
        self.input_handler = input_handler
        self.output_handler = output_handler

        self.data_model = TaskList()

        self.dispatch_table = {
            1: (ActionCode.SWITCH_COLLECTION, self._switch_current_collection),
            2: (ActionCode.CREATE_COLLECTION, self._create_collection),
            3: (ActionCode.SHOW_COLLECTIONS, self._show_collections),
            4: (ActionCode.UPDATE_COLLECTION, self._update_collection),
            5: (ActionCode.DELETE_COLLECTION, self._delete_collection),
            6: (ActionCode.CLEAR_COLLECTION, self._clear_collection),
            7: (ActionCode.CREATE_TASK, self._create_task),
            8: (ActionCode.SHOW_TASKS, self._show_tasks),
            9: (ActionCode.UPDATE_TASK_PROPERTIES, self._update_task_properties),
            10: (ActionCode.UPDATE_TASK_STATUS, self._update_task_status),
            11: (ActionCode.DELETE_TASK, self._delete_task),
            12: (ActionCode.KILL_APP, self._kill_app),
        }

        self.dispatch_table: dict[int, tuple[ActionCode, Callable]]

        self.is_app_running = False
    
    def run(self):
        self._mainloop()

    @handle_app_errors
    def process(self):
        self.output_handler.print_app_menu()

        user_action_input = self.input_handler.get_user_input(prompt="Taper le nombre qui correspond à l'action voulu: \n>>> ", is_action_code=True)

        clear_terminal()

        try:
            action_code, action_function = self.dispatch_table[user_action_input]
        except KeyError:
            raise TDL_ActionNotFoundError("Action not found. Please tap a valid number.")

        input_list = []

        for i in range(get_tuple_length(MessageType.PROMPT, action_code)):
            self.output_handler.print_prompt(action_code, i)
            temp_input = self.input_handler.get_user_input(f"(collection::{self.data_model.current_collection.name})>>> ")

            input_list.append(temp_input)

        function_result = action_function(*input_list)

        # these lines are executed only if action_function raises no Exception. If it raises an Exception, the decorator handles it and does a return so these lines are never executed

        self.output_handler.print_success(action_code, function_result)

        if not action_code == ActionCode.KILL_APP:
            self.input_handler.get_user_input(validate_only=True)
            clear_terminal()

    def _mainloop(self):
        clear_terminal()
        
        self.is_app_running = True

        self.output_handler.print_app_header()

        while self.is_app_running:
            self.process()

    def _switch_current_collection(self, target_name: str) -> str:
        return self.data_model.switch_current_collection(target_name)

    def _create_collection(self, collection_name: str) -> str:
        return self.data_model.create_collection(collection_name)

    def _show_collections(self) -> list[str]:
        return self.data_model.get_data()

    def _update_collection(self, new_name: str) -> tuple[str, str]:
        return self.data_model.rename_collection(new_name)

    def _delete_collection(self, target_name: str) -> str:
        return self.data_model.delete_collection(target_name)

    def _clear_collection(self) -> str:
        return self.data_model.clear_collection()

    def _create_task(self, name: str, description: str) -> tuple[str, str]:
        return self.data_model.current_collection.create_task(name, description)

    def _show_tasks(self) -> list[str]:
        return self.data_model.current_collection.get_data()
    
    def _update_task_properties(self, property: Literal["name", "description"], target_name: str, property_content: str) -> tuple[str, str]:
        return self.data_model.current_collection.update_task_property(property, target_name, property_content)

    def _update_task_status(self, target_name: str) -> tuple[str, str]:
        return self.data_model.current_collection.update_task_status(target_name)

    def _delete_task(self, target_name: str) -> tuple[str, str]:
        return self.data_model.current_collection.delete_task(target_name)

    def _kill_app(self) -> None:
        self.is_app_running = False

#TEST:
_output = OutPutHandler()
_input = InputHandler()

app = App(_input, _output)

app.run()
