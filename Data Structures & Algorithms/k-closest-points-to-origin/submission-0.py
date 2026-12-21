class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for p in points:
            distance = math.sqrt(p[0]**2 + p[1]**2)
            heapq.heappush(heap, (distance, p))
        
        result = []

        while k > 0:
            item = heapq.heappop(heap)
            result.append(item[1])
            k -= 1
        return result