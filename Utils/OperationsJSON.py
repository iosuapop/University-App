import json

class OperationsJSON:

    @staticmethod
    def read_json(filename: str, cls) -> list:
        try:
            with open(filename, 'r') as file:
                data = json.load(file)
                return [cls.from_json(item) for item in data]

        except (FileNotFoundError, json.JSONDecodeError) as e:
            print("error:", e)
            return []

    @staticmethod
    def write_json(filename: str, data: list) -> None:
        with open(filename, 'w') as file:
            json.dump([item.to_json() for item in data], file, indent=1)
