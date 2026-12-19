class TimeMap:

    def __init__(self):
        self.hash_map = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hash_map[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key in self.hash_map:
            values = self.hash_map[key]
            l, h = 0, len(values)-1
            result = -1
            while l<=h:
                m = (l + h) // 2
                if values[m][1] <= timestamp:
                    l = m + 1
                    result = m
                else:
                    h = m - 1
            if result != -1:
                return values[result][0]
            else:
                return ""
        else:
            return ""


        
