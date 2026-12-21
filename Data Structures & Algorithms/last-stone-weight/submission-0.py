class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for s in stones:
            heapq.heappush(heap, -s)
        

        
        while heap:
            first = -heapq.heappop(heap)
            if heap:
                second = -heapq.heappop(heap)
                if first != second:
                    heapq.heappush(heap, -abs(first - second))
            else:
                return first
        
        return 0