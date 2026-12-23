class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        taskFrequency = {}

        for t in tasks:
            taskFrequency[t] = taskFrequency.get(t, 0) + 1
        

        heap = []

        for k, v in taskFrequency.items():
            heapq.heappush(heap , -v)
        
        queue = deque()
        time = 0
        while queue or heap:
            if not heap and queue:
                next_time, freq = queue.popleft()
                heapq.heappush(heap, -freq)
                time = next_time
            else:
                time += 1
                mostFrequentTask = -heapq.heappop(heap)
                mostFrequentTask -= 1
                if mostFrequentTask:
                    queue.append((time + n, mostFrequentTask))
                if queue and queue[0][0] == time:
                    heapq.heappush(heap, -queue.popleft()[1])
            
        return time


            
        