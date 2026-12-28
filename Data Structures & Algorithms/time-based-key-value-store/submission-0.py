class TimeMap:

    def __init__(self):
        # key to list of tuples (timestamp, value)
        self.timeMap = {}


    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.timeMap:
            self.timeMap[key].append((timestamp, value))
        else:
            self.timeMap[key] = [(timestamp, value)]
        
    def get(self, key: str, timestamp: int) -> str:
        if key in self.timeMap:
            l, r = 0, len(self.timeMap[key]) - 1
            while l < r:
                m = (l + r) // 2
                if self.timeMap[key][m][0] == timestamp:
                    return self.timeMap[key][m][1]
                elif self.timeMap[key][m][0] > timestamp:
                    r = m - 1
                else:
                    l = m + 1
            if r != -1:
                return self.timeMap[key][r][1]
            else:
                return ""



