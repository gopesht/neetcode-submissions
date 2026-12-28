class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        interim = nums[:]
        n = len(nums)
        def backtrack(i:int) -> None:
            nonlocal result, interim
            if i == n:
                result.append(interim[:])
            for j in range(i, n):
                t = interim[i]
                interim[i] = interim[j]
                interim[j] = t
                backtrack(i+1)
                t = interim[i]
                interim[i] = interim[j]
                interim[j] = t
        
        backtrack(0)
        return result