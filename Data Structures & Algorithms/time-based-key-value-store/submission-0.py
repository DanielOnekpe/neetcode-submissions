class TimeMap:
    """
from types import resolve_bases
    We need a dictionary with dictionarys inside then binary find the 
    """

    def __init__(self):
        self.time_store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        val = self.time_store.get(key, [])  
        val.append([value, timestamp])
        self.time_store[key] = val     

    def get(self, key: str, timestamp: int) -> str:
        val = self.time_store.get(key, [])

        l = 0
        r = len(val) - 1
        res = ""

        while l <= r:
            m = (l + r) // 2
            value, time = val[m]

            if time > timestamp:
                r = m - 1
            elif time < timestamp:
                l = m + 1
                res = value
            else:
                return value
        
        return res
