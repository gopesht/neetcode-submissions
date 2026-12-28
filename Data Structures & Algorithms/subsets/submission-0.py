class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        interim = []
        def backtrack(i:int, n: int, nums: List[int]) -> None:
            nonlocal result, interim
            result.append(interim[:])
            for j in range(i, n):
                interim.append(nums[j])
                print(interim)
                backtrack(j+1, n, nums)
                del interim[-1]
        
        backtrack(0, len(nums), nums)
        return result




