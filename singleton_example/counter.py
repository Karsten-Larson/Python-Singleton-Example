import threading

class Counter:
    _instance = None
    _count: int = 0

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Counter, cls).__new__(cls)
        return cls._instance

    def get_count(self) -> int:
        return self._count

    def increment_count(self) -> int:
        self._count += 1
        return self._count


class ThreadSafeCounter:
    _instance = None
    _lock = threading.Lock()
    _count: int = 0

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super(ThreadSafeCounter, cls).__new__(cls)
        return cls._instance

    def get_count(self) -> int:
        return self._count

    def increment_count(self) -> int:
        with self._lock:
            self._count += 1
            return self._count