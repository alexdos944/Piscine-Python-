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

    def stats(self) -> str:
        name = type(self).__name__.replace("Processor", " Processor")
        return (
            f"{name}: total {self._total} items processed, "
            f"remaining {len(self._items)} on processor"
        )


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


class ExportPlugin(typing.Protocol):

    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CSVExport:

    def process_output(self, data: list[tuple[int, str]]) -> None:
        values = [text for rank, text in data]
        print("CSV Output:")
        print(",".join(values))


class JSONExport:

    def process_output(self, data: list[tuple[int, str]]) -> None:
        pairs = [f'"item_{rank}": "{text}"' for rank, text in data]
        print("JSON Output:")
        print("{" + ", ".join(pairs) + "}")


class DataStream:

    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self._processors:
            print("No processor found, no data")
        else:
            for proc in self._processors:
                print(proc.stats())

    def process_stream(self, stream: list[typing.Any]) -> None:
        for x in stream:
            handled = False
            for proc in self._processors:
                if proc.validate(x):
                    proc.ingest(x)
                    handled = True
                    break
            if not handled:
                print(
                    f"DataStream error - Can't process element in stream: {x}"
                    )

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self._processors:
            data: list[tuple[int, str]] = []
            for _ in range(nb):
                if not proc._items:
                    break
                data.append(proc.output())
            plugin.process_output(data)


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===")
    print()
    print("Initialize Data Stream...")
    stream = DataStream()
    print()
    stream.print_processors_stats()
    print()
    print("Registering Processors")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())
    print()
    batch1: list[typing.Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead",
            },
            {
                "log_level": "INFO",
                "log_message": "User wil is connected",
            },
        ],
        42,
        ["Hi", "five"],
    ]
    print(f"Send first batch of data on stream: {batch1}")
    stream.process_stream(batch1)
    print()
    stream.print_processors_stats()
    print()
    print("Send 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, CSVExport())
    print()
    stream.print_processors_stats()
    print()
    batch2: list[typing.Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {
                "log_level": "ERROR",
                "log_message": "500 server crash",
            },
            {
                "log_level": "NOTICE",
                "log_message": "Certificate expires in 10 days",
            },
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]
    print(f"Send another batch of data: {batch2}")
    stream.process_stream(batch2)
    print()
    stream.print_processors_stats()
    print()
    print("Send 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONExport())
    print()
    stream.print_processors_stats()
