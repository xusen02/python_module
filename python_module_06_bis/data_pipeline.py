from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self):
        self._data: list[str] = []
        self._rank = 0
        self._total_ingested = 0
        self._total_output = 0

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
        self._total_output += 1
        return rank, data


class NumericProcessor(DataProcessor):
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
            self._total_ingested += len(data)
        else:
            self._data.append(str(data))
            self._total_ingested += 1


class TextProcessor(DataProcessor):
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
            self._total_ingested += len(data)
        else:
            self._data.append(data)
            self._total_ingested += 1


class LogProcessor(DataProcessor):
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
            self._total_ingested += len(data)
        else:
            self._data.append(
                f"{data['log_level']}: {data['log_message']}"
            )
            self._total_ingested += 1


class DataStream:
    def __init__(self):
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        if not isinstance(proc, DataProcessor):
            raise TypeError("Invalid Processor")

        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for data in stream:
            processed = False

            for processor in self._processors:
                if processor.validate(data):
                    processor.ingest(data)
                    processed = True
                    break

            if not processed:
                print(f"Error: No processor can handle: {data}")

    def print_processors_stats(self) -> None:
        print("== Processor Statistics ==")
        if not self._processors:
            print("No processor found, no data")
            return

        for processor in self._processors:
            print(f"{processor.__class__.__name__}:")
            print(f" Total ingested: {processor._total_ingested}")
            print(f" Total ouput: {processor._total_output}")
            print(f" pending data: {len(processor._data)}")
    
    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:


class  ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:



if __name__ == "__main__":
    stream = DataStream()

    numeric = NumericProcessor()
    text = TextProcessor()
    logs = LogProcessor()

    stream.register_processor(numeric)
    stream.register_processor(text)
    stream.register_processor(logs)

    data = [
        42,
        3.14,
        [10, 20, 30],
        "Hello World",
        ["バカ", "アホ"],
        {"log_level": "INFO", "log_message": "System started"},
        {"log_level": "ERROR", "log_message": "Connection failed"},
        [
            {"log_level": "WARNING", "log_message": "Low memory"},
            {"log_level": "DEBUG", "log_message": "Debugging enabled"}
        ],
        True
    ]

    print("== Processing Data Stream ==")
    stream.process_stream(data)

    print()
    stream.print_processors_stats()

    print("\n== Consuming Processor Data ==")

    for processor in stream._processors:
        print(f"\n{processor.__class__.__name__}:")

        while processor._data:
            rank, result = processor.output()
            print(f"  Rank {rank}: {result}")

    print()
    stream.print_processors_stats()
