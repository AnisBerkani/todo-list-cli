from errors import TDL_ObjectNotFoundError, TDL_ObjectDuplicationError, TDL_DefaultCollectionError
from tdl_collection import Collection, CollectionType


class TaskList:
    def __init__(self):
        self._default_collection = Collection("__default__")
        self.data : list[Collection] = [self._default_collection]
        self.current_collection = self.data[0]

    def get_collection(self, name: str) -> Collection:
        for collection in self.data:
            if collection.name == name:
                return collection
            
        raise TDL_ObjectNotFoundError(f"Collection: <{name}> does not exist. Make sur to write the exact one.")
    
    def collection_exists(self, target_name: str) -> bool:
        try:
            _ = self.get_collection(target_name)
            return True

        except TDL_ObjectNotFoundError:
            return False
        
    def switch_current_collection(self, target_name: str) -> str:
        collection = self.get_collection(target_name)
        self.current_collection = collection

        return target_name

    def create_collection(self, name: str) -> str:
        if self.collection_exists(name):
            raise TDL_ObjectDuplicationError(f"Collection: {name} exists. Please try another name.")
        
        collection = Collection(name, CollectionType.CUSTOM)
        self.data.append(collection)

        return collection.name

    def delete_collection(self, target_name: str) -> str:
        collection = self.get_collection(target_name)

        if collection == self._default_collection:
            raise TDL_DefaultCollectionError("You are not allowed to delete the default collection.")

        self.data.remove(collection)

        return target_name

    def rename_collection(self, new_name) -> tuple[str, str]:
        if self.collection_exists(new_name):
            raise TDL_ObjectDuplicationError(f"name: <{new_name}> is already used. Please try another one.")

        if self.current_collection == self._default_collection:
            raise TDL_DefaultCollectionError("you have not the right to rename the default collection.")

        old_name = self.current_collection.name

        self.current_collection.name = new_name

        return old_name, self.current_collection.name

    def clear_collection(self) -> str:
        self.current_collection.clear_collection()
        return self.current_collection.name

    def get_data(self) -> list[str]:
        data = [collection.name for collection in self.data]
        return data