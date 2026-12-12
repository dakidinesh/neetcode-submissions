class TimeMap:
    def __init__(self):
        self.keyStore = {}
        self.timeStore = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keyStore:
            self.keyStore[key] = []
            self.timeStore[key] = []
        self.keyStore[key].append(value)
        self.timeStore[key].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keyStore:
            return ""
        values = self.keyStore[key]
        times = self.timeStore[key]
        l, r = 0, len(times) - 1
        res = ""
        while l <= r:
            m = (l + r) // 2
            if times[m] <= timestamp:
                res = values[m]
                l = m + 1
            else:
                r = m - 1
        return res