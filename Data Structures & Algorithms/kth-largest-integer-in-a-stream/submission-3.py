class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        self.k = k
        if len(nums) > 0:
            for i in range(min(k, len(nums))):
                heapq.heappush(self.heap, nums[i])
            
            for i in range(k, len(nums)):
                heapq.heappush(self.heap, nums[i])
                while self.heap and len(self.heap) > k:
                    heapq.heappop(self.heap)
            

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        while self.heap and len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
        
