from collections import defaultdict
from bisect import bisect_right

class TimeMap:

    def __init__(self):
        self.times: Dict[str, list[tuple(int,str)]] = defaultdict(list)
        # {"ba":[(time,value)]}
        self.values: Dict[str, list[tuple(int,str)]] = defaultdict(list)


    def set(self, key: str, value: str, timestamp: int) -> None:
        # set values
        self.times[key].append(timestamp)
        self.values[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        ts = self.times.get(key)

        if not ts:
            return ""

        idx = bisect_right(self.times[key],timestamp) - 1 # bisect for timestamp

        if idx < 0:
            return ""
        
        else:
            return self.values[key][idx] # return either the match or one minus (which would be the last slot)
        
