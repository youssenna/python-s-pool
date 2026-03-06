from abc import ABC, abstractmethod
from typing import List, Any, Optional, Dict, Union


class DataStream(ABC):
    def __init__(self, stream_id: str):
        self.stream_id: str = stream_id

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str: ...

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria is not None:
            print(criteria, end="")

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return {}


class SensorStream(DataStream):
    def process_batch(self, data_batch: List[Any]) -> str:
        self.info: str = (f"Stream ID: {self.stream_id}, "
                          f"Type: {data_batch[0].get('Type')}")
        self.filter_data(data_batch)
        return (f"- Sensor data: {len(self.data_filtered)}"
                " readings processed")

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        super().filter_data(data_batch, criteria)
        self.data_filtered: List[Any] = [
                f"{k}:" + f"{v}" for k, v in data_batch[0].items()
                if k in ["temp", "humidity", "pressure"]
        ]
        temps = [float(x.split(":")[1]) for x in self.data_filtered
                 if x.split(":")[0] == "temp"]
        self.avg_temp: float = sum(temps) / len(temps)
        return self.data_filtered

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        status: Dict[str, Union[str, int, float]] = super().get_stats()
        status.update({"Sensor analysis": str(len(self.data_filtered)) +
                       " readings processed"})
        status.update({"avg temp": f"{self.avg_temp}°C"})
        return status


class TransactionStream(DataStream):
    def process_batch(self, data_batch: List[Any]) -> str:
        self.info: str = (f"Stream ID: {self.stream_id}, "
                          f"Type: {data_batch[0].get('Type')}")
        self.filter_data(data_batch)
        return (f"- Transaction data: {len(self.data_filtered)} operations "
                "processed")

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        super().filter_data(data_batch, criteria)
        self.data_filtered: List[Any] = [
                f"{k}:" + f"{v}" for k, v in data_batch[0].items()
                if k in ["buy", "sell"]
        ]
        self.data_filtered.extend([
            f"{k}:" + f"{v}" for k, v in data_batch[1].items()
            if k in ["buy", "sell"]]
        )
        total_buy = [float(x.split(":")[1]) for x in self.data_filtered
                     if x.split(":")[0] == "buy"]
        total_sell = [float(x.split(":")[1]) for x in self.data_filtered
                      if x.split(":")[0] == "sell"]
        self.net_flow = sum(total_buy) - sum(total_sell)
        return self.data_filtered

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        status: Dict[str, Union[str, int, float]] = super().get_stats()
        status.update({"Transaction analysis": str(len(self.data_filtered)) +
                       " operations"})
        status.update({"net flow": f"{"+" if self.net_flow > 0 else ''}"
                       f"{int(self.net_flow)} units"})
        return status


class EventStream(DataStream):
    def process_batch(self, data_batch: List[Any]) -> str:
        self.info: str = (f"Stream ID: {self.stream_id}, "
                          f"Type: {data_batch[0].get('Type')}")
        self.filter_data(data_batch)
        return (f"- Event data: {len(self.data_filtered)} events processed")

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        super().filter_data(data_batch, criteria)
        data: List[Any] = [
            f"{k}" for k in data_batch[1:]
            if k in ["error", "login", "logout"]
        ]

        self.data_filtered = []
        self.error = 0
        for x in data:
            if x not in self.data_filtered:
                self.data_filtered.append(x)
            if x == "error":
                self.error += 1
        return self.data_filtered

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        status: Dict[str, Union[str, int, float]] = super().get_stats()
        status.update({"Event analysis": str(len(self.data_filtered)) +
                       "  events"})
        status.update({"error": int(self.error)})
        return status


class StreamProcessor:
    def get_stats(self, objs: List[DataStream], lst_data: List[List[Any]]
                  ) -> None:
        try:
            for obj, data in zip(objs, lst_data):
                print(obj.process_batch(data))
        except Exception as e:
            print("Error until handle any stream type through polymorphism")
            print(f"Detail: {e}")

    def filter(self, objs: List[DataStream], lst_data: List[List[Any]],
               High_priority: bool = True) -> None:
        if High_priority:
            print("Stream filtering active: High-priority data only")
            try:
                for obj, data in zip(objs, lst_data):
                    if isinstance(obj, SensorStream):
                        len_ = 0
                        for k in obj.filter_data(data):
                            try:
                                if (int(k.split(":")[1]) > 27
                                   and k.split(":")[0] == 'temp'):
                                    len_ += 1
                                elif (float(k.split(":")[1]) > 1000
                                      and k.split(":")[0] == "pressure"):
                                    len_ += 1
                            except Exception as e:
                                print("Error: invalid syntax")
                                print(f"Detail: {e}")
                    elif isinstance(obj, TransactionStream):
                        len_tran = 0
                        for k in obj.filter_data(data):
                            try:
                                if float(k.split(":")[1]) > 1000:
                                    len_tran += 1
                            except Exception as e:
                                print("Error: invalid syntax")
                                print(f"Detail: {e}")

                print(f"Filtered results: {len_} critical sensor alerts,"
                      f" {len_tran} large transaction")
            except Exception as e:
                print("Error until stream filtering")
                print(f"Detail: {e}")
        else:
            print("Stream filtering active: all data")
            try:
                len_ = 0
                len_tran = 0
                for obj, data in zip(objs, lst_data):
                    if isinstance(obj, SensorStream):
                        len_ = len(obj.filter_data(data))
                    elif isinstance(obj, TransactionStream):
                        len_tran = len(obj.filter_data(data))

                print(f"Filtered results: {len_} critical sensor alerts,"
                      f" {len_tran} large transaction")
            except Exception as e:
                print("Error until stream filtering")
                print(f"Detail: {e}")


def main():
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")
    print("Initializing Sensor Stream...")
    sensor_data: List[Dict[str, Union[str, int, float]]] = [
        {
            "Type": "Environmental Data",
            "temp": 22.5,
            "humidity": 65,
            "pressure": 1013,
            "test1": 12,
            "test2": 0
        }
    ]
    sensor_stream = SensorStream("SENSOR_001")
    sensor_stream.process_batch(sensor_data)
    print(sensor_stream.info)
    filterd = sensor_stream.filter_data(sensor_data,
                                        "Processing sensor batch: ")
    last = True
    print("[", end="")
    for k in filterd:
        if not last:
            print(", ", end="")
        print(f"{k}", end="")
        last = False
    print("]")
    last = True
    for k, v in sensor_stream.get_stats().items():
        if not last:
            print(", ", end="")
        print(f"{k}: {v}", end="")
        last = False
    print()
    sensor_stream.get_stats()

    #
    print("\nInitializing Transaction Stream...")
    transaction: List[Dict[str, Union[str, int, float]]] = [
        {
            "Type": "Financial Data",
            "buy": 100,
            "sell": 150,
            "pressure": 1013,
            "test1": 12,
            "test2": 0
        },
        {"buy": 75}
    ]
    transaction_stream = TransactionStream("TRANS_001")
    transaction_stream.process_batch(transaction)
    print(transaction_stream.info)
    filterd = transaction_stream.filter_data(
        transaction,
        "Processing transaction batch: "
    )
    last = True
    print("[", end="")
    for k in filterd:
        if not last:
            print(", ", end="")
        print(f"{k}", end="")
        last = False
    print("]")
    last = True
    for k, v in transaction_stream.get_stats().items():
        if not last:
            print(", ", end="")
        print(f"{k}: {v}", end="")
        last = False
    print()
    transaction_stream.get_stats()

    # print([f"{k}:{v}" for k, v in filterd[0].items()])
    print("\nInitializing Event Stream...")
    event_data: List[Any] = [
        {"Type": "System Events"},
        "login",
        "error",
        "warnning",
        "logout",
        "error"
        "tst1",
        "testuser"
    ]
    event_stream = EventStream("EVENT_001")
    event_stream.process_batch(event_data)
    print(event_stream.info)
    filterd = event_stream.filter_data(
        event_data,
        "Processing event batch: "
    )
    last = True
    print("[", end="")
    for k in filterd:
        if not last:
            print(", ", end="")
        print(f"{k}", end="")
        last = False
    print("]")
    last = True
    for k, v in event_stream.get_stats().items():
        if not last:
            print(", ", end="")
        if k == "error":
            print(f"{v} error detected")
            break
        print(f"{k}: {v}", end="")
        last = False
    print()
    event_stream.get_stats()

    print("=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...")
    objs: List[DataStream] = [
        SensorStream("SENSOR_002"),
        TransactionStream("TRANS_002"),
        EventStream("EVENT_002")
    ]

    data: List[List[Any]] = [
        [
            {
                "Type": "Environmental Data",
                "temp": 30,
                "pressure": 1013,
                "test1": 12,
                "test2": 0
            }
        ],
        [
            {
                "Type": "Financial Data",
                "buy": 100000,
                "sell": 12,
                "pressure": 1013,
                "test1": 12,
                "test2": 0
            },
            {
                "buy": 75,
                "sell": 44
            }
        ],
        [
            {"Type": "System Events"},
            "login",
            "error",
            "warnning",
            "logout",
            "error"
            "tst1",
            "testuser"
        ]
    ]
    stream = StreamProcessor()
    stream.get_stats(objs, data)
    print("")
    stream.filter(objs, data)
    print("\nAll streams processed successfully. Nexus throughput optimal.")


if __name__ == "__main__":
    main()
