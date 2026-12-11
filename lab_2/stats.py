class StationStats:
    def __init__(self) -> None:
        self._min = float('inf')
        self._max = float('-inf')
        self._sum = 0.0
        self._count = 0

    def update(self, value: float) -> None:
        """Учёт очередного измерения."""
        if value < self._min:
            self._min = value
        if value > self._max:
            self._max = value
        self._sum += value
        self._count += 1

    def merge(self, other: "StationStats") -> None:
        """Объединение со статистикой другого объекта."""
        if other._count == 0:
            return
        if other._min < self._min:
            self._min = other._min
        if other._max > self._max:
            self._max = other._max
        self._sum += other._sum
        self._count += other._count

    @property
    def min(self) -> float:
        return self._min

    @property
    def max(self) -> float:
        return self._max

    @property
    def mean(self) -> float:
        return self._sum / self._count if self._count > 0 else 0.0

    @property
    def count(self) -> int:
        return self._count

    def __repr__(self) -> str:
        return f"{self._min:.1f};{self.mean:.1f};{self._max:.1f}"