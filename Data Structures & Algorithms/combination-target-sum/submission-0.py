class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        result, interim = [], []

        def backtrack(currentSum: int, currentIdx: int):
            nonlocal result, interim
            if currentSum == target:
                result.append(interim[:])
                return
            
            if currentSum > target:
                return
            

            
            for j in range(currentIdx, len(nums)):
                interim.append(nums[j])
                backtrack(currentSum+nums[j], j)
                del interim[-1]
        

        backtrack(0,0)
        return result