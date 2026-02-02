class Entity:
    """
    Entity: the class that represents the Entity (identifier)

    Atributes:
        id: int
    """
    def __init__(self, id: int) -> None:
        """
        Constructor

        :param id: int

        :return: None
        """
        self.__id = id

    def get_id(self) -> int:
        """
        get_id: Returns the id
        :return: int
        """
        return self.__id

    def __str__(self) -> str:
        """
        __str__: Returns the string representation of the Entity
        :return: string
        """
        return "Entity(ID : {0})".format(self.get_id())

    def __eq__(self, other: object) -> bool:
        """
        __eq__: Compares two Entity objects for equality based on their IDs
        :param other: Entity
        :return: bool
        """
        if not isinstance(other, Entity):
            return False
        return self.get_id() == other.get_id()