from enum import Enum, auto

class MessageType(Enum):
    PROMPT = auto()
    SUCCESS = auto()

class ActionCode(Enum):
    # collection related actions: 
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
        ActionCode.CREATE_COLLECTION: ("- Tap the name of the collection you wish to create: ",),
        ActionCode.SHOW_COLLECTIONS: (),
        ActionCode.UPDATE_COLLECTION: ("- Tap the name to change the new collection"),
        ActionCode.DELETE_COLLECTION: (),
        ActionCode.CLEAR_COLLECTION: (),
        ActionCode.CREATE_TASK: (),
        ActionCode.SHOW_TASKS: (),
        ActionCode.UPDATE_TASK_PROPERTIES: (),
        ActionCode.UPDATE_TASK_STATUS: (),
        ActionCode.DELETE_TASK: (),
        ActionCode.KILL_APP: ()
    },

    MessageType.SUCCESS: {
        ActionCode.CREATE_COLLECTION: ("Collection created succesfully."),
        ActionCode.SHOW_COLLECTIONS: (),
        ActionCode.UPDATE_COLLECTION: (),
        ActionCode.DELETE_COLLECTION: (),
        ActionCode.CLEAR_COLLECTION: (),
        ActionCode.CREATE_TASK: (),
        ActionCode.SHOW_TASKS: (),
        ActionCode.UPDATE_TASK_PROPERTIES: (),
        ActionCode.UPDATE_TASK_STATUS: (),
        ActionCode.DELETE_TASK: (),
    }
}
