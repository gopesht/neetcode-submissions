class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result, interim = [], []
        candidates.sort()
        def backtrack(currentSum: int, currentIdx: int):
            nonlocal result, interim
            if currentSum == target:
                result.append(interim[:])
                return
            
            if currentSum > target:
                return
            

            j = currentIdx
            while j < len(candidates):
                interim.append(candidates[j])
                backtrack(currentSum+candidates[j], j+1)
                del interim[-1]
                while j+1 < len(candidates) and candidates[j] ==    candidates[j+1]:
                    j+=1
                j+=1

        

        backtrack(0,0)
        return result