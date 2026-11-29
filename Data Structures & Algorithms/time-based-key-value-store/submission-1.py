class TimeMap:

    def __init__(self):
        self.time = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        time_list = self.time[key]

        start = 0
        end = len(time_list) - 1

        max_timestamp = time_list[0][0] if time_list else None
        word = ""

        while start <= end:
            mid = (start + end) // 2

            if time_list[mid][0] == timestamp:
                return time_list[mid][1]
            elif time_list[mid][0] > timestamp:
                end = mid - 1
            else:
                max_timestamp = time_list[mid][0]
                word = time_list[mid][1]
                start = mid + 1
        return word
        



        
