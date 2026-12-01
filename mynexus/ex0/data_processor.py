import abc
import typing


class DataProcessor(abc.ABC):

    def __init__(self) -> None:
        self._items: list[tuple[int, str]] = []
        self._total = 0

    @abc.abstractmethod
    def validate(self, data: typing.Any) -> bool:
        ...

    @abc.abstractmethod
    def ingest(self, data: typing.Any) -> None:
        ...

    def output(self) -> tuple[int, str]:
        return self._items.pop(0)


class NumericProcessor(DataProcessor):

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, (int, float)):
            return isinstance(data, (int, float))
        elif isinstance(data, list):
            return all(isinstance(x, (int, float)) for x in data)
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            for x in data:
                self._items.append((self._total, str(x)))
                self._total += 1
        else:
            self._items.append((self._total, str(data)))
            self._total += 1


class TextProcessor(DataProcessor):

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, str):
            return isinstance(data, str)
        elif isinstance(data, list):
            return all(isinstance(x, str) for x in data)
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            for x in data:
                self._items.append((self._total, str(x)))
                self._total += 1
        else:
            self._items.append((self._total, str(data)))
            self._total += 1


class LogProcessor(DataProcessor):

    def _valid_entry(self, entry: typing.Any) -> bool:
        return (
            isinstance(entry, dict)
            and all(isinstance(k, str) and isinstance(v, str)
                    for k, v in entry.items())
            and "log_level" in entry
            and "log_message" in entry
        )

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            return all(self._valid_entry(x) for x in data)
        return self._valid_entry(data)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, list):
            for x in data:
                text = f"{x['log_level']}: {x['log_message']}"
                self._items.append((self._total, text))
                self._total += 1
        else:
            text = f"{data['log_level']}: {data['log_message']}"
            self._items.append((self._total, text))
            self._total += 1


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")
    print()
    print("Testing Numeric Processor...")
    n = NumericProcessor()
    print(f"Trying to validate input '42': {n.validate(42)}")
    print(f"Trying to validate input 'Hello': {n.validate('Hello')}")
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        n.ingest("foo")
    except ValueError as e:
        print(f"Got exception: {e}")
    data: list[int | float] = [1, 2, 3, 4, 5]
    print(f"Processing data: {data}")
    n.ingest(data)
    print("Extracting 3 values...")
    for _ in range(3):
        rank, value = n.output()
        print(f"Numeric value {rank}: {value}")
    print()
    t = TextProcessor()
    print("Testing Text Processor...")
    print(f"Trying to validate input '42': {t.validate(42)}")
    dic = ["Hello", "Nexus", "World"]
    print(f"Processing data: {dic}")
    t.ingest(dic)
    print("Extracting 1 value...")
    for _ in range(1):
        rank, value = t.output()
        print(f"Text value {rank}: {value}")
    print()
    print("Testing Log Processor...")
    lg = LogProcessor()
    print(f"Trying to validate input 'Hello': {lg.validate('Hello')}")
    entries = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f"Processing data: {entries}")
    lg.ingest(entries)
    print("Extracting 2 values...")
    for _ in range(2):
        rank, value = lg.output()
        print(f"Log entry {rank}: {value}")
