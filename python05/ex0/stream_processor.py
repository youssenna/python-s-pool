from abc import ABC, abstractmethod
from typing import Any, List


class DataProcessor(ABC):
    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def format_output(self, result: str) -> str:
        return result


class NumericProcessor(DataProcessor):
    def process(self, data: Any) -> str:
        self.validate(data)
        return (data)

    def validate(self, data: Any) -> bool:
        try:
            if type(data) is int or type(data) is float:
                self.sum: int = data
                self.len: int = 1
                self.avg: int = data
            else:
                self.sum: int = 0
                self.len: int = 0
                self.avg: int = 0
                for x in data:
                    self.sum += int(x)
                    self.len += 1
                    self.avg = self.sum / self.len
            self.validate_str: str = "Numeric data verified"
            return True
        except ValueError:
            self.validate_str = "Problem until Numeric data verification"
            return False

    def format_output(self, result: str) -> str:
        return (super().format_output(result) +
                f"Processed {self.len} numeric values, sum="
                f"{self.sum}, avg={self.avg}")


class TextProcessor(DataProcessor):
    def process(self, data: Any) -> str:
        self.validate(data)
        return f"{data}"

    def validate(self, data: Any) -> bool:
        if type(data) is str:
            self.ch_len: int = len(data)
            self.w_len: int = len(data.split())
            self.validate_str: str = "Text data verified"
            return True
        else:
            self.validate_str = "Text data verification error"
            return False

    def format_output(self, result: str) -> str:
        return (super().format_output(result) +
                f"Processed text: {self.ch_len} characters, "
                f"{self.w_len} words")


class LogProcessor(DataProcessor):
    def process(self, data: Any) -> str:
        self.validate(data)
        return f"{self.key}: {self.value}"

    def validate(self, data: Any) -> bool:
        dict_keys: list = []
        for x in data:
            dict_keys.append(x)
        if "ERROR" in dict_keys:
            self.out: str = "ALERT"
        else:
            self.out = "INFO"
        if len(dict_keys) == 1:
            self.validate_str: str = "Log entry verified"
            self.key: str = dict_keys[0]
            self.value: str = data[self.key]
            return True
        else:
            self.validate_str: str = "Log entry error until verification"
            return False

    def format_output(self, result: str) -> str:
        return (super().format_output(result) +
                f"[{self.out}] {self.key} level detected: "
                f"{self.value}")


def main():
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
    print("Initializing Numeric Processor...")
    data: List[int] = [1, 2, 3, 4, 5]
    num_proc: NumericProcessor = NumericProcessor()
    print(f"Processing data: {num_proc.process(data)}")
    print(f"Validation: {num_proc.validate_str}")
    print(f"{num_proc.format_output("Output: ")}")

    print("\nInitializing Text Processor...")
    text: TextProcessor = TextProcessor()

    print(f'Processing data: "{text.process("Hello Nexus World")}"')
    print(f"Validation: {text.validate_str}")
    print(f"{text.format_output("Output: ")}")

    log: LogProcessor = LogProcessor()
    print("\nInitializing Log Processor...")
    print(f'Processing data: "{log.process({"ERROR": "Connection timeout"})}"')
    print(f"Validation: {log.validate_str}")
    print(f"{log.format_output("Output: ")}")
    num: DataProcessor = NumericProcessor()
    text: DataProcessor = TextProcessor()
    log: DataProcessor = LogProcessor()
    print("\n=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")
    num.process([1, 2, 3])
    print(num.format_output("Result 1: "))
    text.process("hello world")
    print(text.format_output("Result 2: "))
    log.process({"INFO": "System ready"})
    print(log.format_output("Result 3: "))

    print("\nFoundation systems online. Nexus ready for advanced streams.")


if __name__ == "__main__":
    main()
