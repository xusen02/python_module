from abc import ABC, abstractmethod
from typing import Any


class DataProccesor(ABC):
    def __init__(self):
        self._data: list[str] = []
        self._rank = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._data:
            raise IndexError(
                "No Data link to trobleshoot:"
                "https://www.flickr.com/photos/ronnyackerman667/6065510171"
            )
        data = self._data.pop(0)
        rank = self._rank
        self._rank += 1
        return rank, data


class NumericProcessor(DataProccesor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            return all(
                isinstance(item, (int, float))
                for item in data
            )
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        if isinstance(data, list):
            self._data.extend(str(item) for item in data)
        else:
            self._data.append(str(data))


class TextProcessor(DataProccesor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(
                isinstance(item, str)
                for item in data
            )
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        if isinstance(data, list):
            self._data.extend(data)
        else:
            self._data.append(data)


class LogProcessor(DataProccesor):
    def validate(self, data: Any) -> bool:
        def valid_log(item):
            return (
                isinstance(item, dict)
                and isinstance(item.get("log_level"), str)
                and isinstance(item.get("log_message"), str)
            )

        if isinstance(data, dict):
            return valid_log(data)

        if isinstance(data, list):
            return all(valid_log(item) for item in data)

        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        if isinstance(data, list):
            self._data.extend(
                f"{item['log_level']}: {item['log_message']}"
                for item in data
            )
        else:
            self._data.append(
                f"{data['log_level']}: {data['log_message']}"
            )


def test_num_pro():
    print("Testing Numeric Processor...")
    processor = NumericProcessor()

    print(
        f" Trying to validate input '42': "
        f"{processor.validate(42)}"
    )
    print(
        f" Trying to validate input '[7, 6, 'バカ']': "
        f"{processor.validate([7, 6, 'バカ'])}"
    )
    print("Test invalid ingestion of string 'foo' without prior validation:")

    try:
        processor.ingest("foo")
    except ValueError as e:
        print(f"Got exception: {e}")

    print("Processing data: [1, 2, 3, 4, 5]")
    processor.ingest([1, 2, 3, 4, 5])

    print("Extracting 3 values...")
    for _ in range(3):
        rank, data = processor.output()
        print(f" Numeric value {rank}: {data}")


def test_text_pro():
    print("Testing Text Processor...")
    processor = TextProcessor()

    print(
        f" Trying to validate input 'バカ': "
        f"{processor.validate('バカ')}"
    )
    print(
        f" Trying to validate input '[7, 'アホ', 'バカ']': "
        f"{processor.validate([7, 'アホ', 'バカ'])}"
    )
    print("Processing data: ['Hello', 'Nexus', 'World']")
    processor.ingest(["Hello", "Nexus", "World"])

    print("Extracting 1 values...")
    for _ in range(1):
        rank, data = processor.output()
        print(f" Numeric value {rank}: {data}")


def test_log_pro():
    print("Testing Log Processor...")
    processor = LogProcessor()
    print(f"Trying to validate input 'Hello': {processor.validate('Hello')}")

    log_data = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server"
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access!!"
        }
    ]

    print(f"Processing data: {log_data}")
    processor.ingest(log_data)

    print("Extracting 2 values...")
    for _ in range(2):
        rank, data = processor.output()
        print(f"Log entry {rank}: {data}")


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")
    test_num_pro()
    print("\n")
    test_text_pro()
    print("\n")
    test_log_pro()
