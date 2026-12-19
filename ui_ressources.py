from enum import Enum, auto

class MessageType(Enum):
    PROMPT = auto()
    SUCCESS = auto()

class ActionCode(Enum):
    # collection related actions:
    SWITCH_COLLECTION = auto() 
    CREATE_COLLECTION = auto()
    SHOW_COLLECTIONS = auto()
    UPDATE_COLLECTION = auto()
    DELETE_COLLECTION = auto()
    CLEAR_COLLECTION = auto()
    
    # task related actions
    CREATE_TASK = auto()
    SHOW_TASKS = auto()
    UPDATE_TASK_PROPERTIES = auto()
    UPDATE_TASK_STATUS = auto()
    DELETE_TASK = auto()
    KILL_APP = auto()

MESSAGES = {
    MessageType.PROMPT: {
        ActionCode.SWITCH_COLLECTION: ("- Enter the name of the collection you wish to switch to:",),
        ActionCode.CREATE_COLLECTION: ("- Enter the name of the collection you wish to create:",),
        ActionCode.SHOW_COLLECTIONS: (),
        ActionCode.UPDATE_COLLECTION: ("- Enter the new name of the collection:",),
        ActionCode.DELETE_COLLECTION: ("- Enter the name of the collection to delete:",),
        ActionCode.CLEAR_COLLECTION: (),
        ActionCode.CREATE_TASK: ("- Enter the name of the task you wish to create:", "- Enter the description of the task you wish to create:"),
        ActionCode.SHOW_TASKS: (),
        ActionCode.UPDATE_TASK_PROPERTIES: ("- Enter the property you wish to update (name or description):", "- Enter the name of the task you wish to update:", "- Enter the new content of the property you wish to update:"),
        ActionCode.UPDATE_TASK_STATUS: ("- Enter the name of the task you wish to update:",),
        ActionCode.DELETE_TASK: ("- Enter the name of the task you wish to delete:",),
        ActionCode.KILL_APP: ()
    },

    MessageType.SUCCESS: {
        ActionCode.SWITCH_COLLECTION: "Current collection: {}",
        ActionCode.CREATE_COLLECTION: "Collection created successfully: {}",
        ActionCode.SHOW_COLLECTIONS: None,
        ActionCode.UPDATE_COLLECTION: "Collection [{}] renamed successfully to: {}",
        ActionCode.DELETE_COLLECTION: "Collection deleted successfully: {}",
        ActionCode.CLEAR_COLLECTION: "Collection cleared successfully: {}",
        ActionCode.CREATE_TASK: "Task {} created successfully in collection: {}",
        ActionCode.SHOW_TASKS: None,
        ActionCode.UPDATE_TASK_PROPERTIES: "Task {} updated successfully. New content: {}",
        ActionCode.UPDATE_TASK_STATUS: "Task: {} status updated successfully. New status: {}",
        ActionCode.DELETE_TASK: "Task deleted successfully: {}",
        ActionCode.KILL_APP: "Thank you for using our application !"
    }
}

MESSAGES: dict[MessageType, dict[ActionCode, tuple[str, ...] | str | None]]

def get_tuple_length(message_type: MessageType, action_code: ActionCode):
    return len(MESSAGES[message_type][action_code])
