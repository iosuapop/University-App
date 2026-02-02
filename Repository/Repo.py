from typing import Generic, TypeVar, List

from Utils.OperationsJSON import OperationsJSON

T = TypeVar("T")

class Repository(Generic[T]):
    def __init__(self, filename: str, cls):
        self._data: List[T] = []
        self._filename = filename
        self._cls = cls

    def add(self, entity: T) -> None:
        if entity in self._data:
            raise Exception(f"Object already exists")
        self._data.append(entity)

    def get_all(self) -> List[T]:
        return list(self._data)

    def find(self, entity_id: int) -> T:
        for e in self._data:
            if e.get_id() == entity_id:
                return e
        raise Exception(f"Object not found")

    def remove(self, entity_id: int) -> None:
        entity = self.find(entity_id)
        self._data.remove(entity)

    def save(self):
        OperationsJSON.write_json(self._filename, self._data)

    def load(self):
        self._data = OperationsJSON.read_json(self._filename, self._cls)
