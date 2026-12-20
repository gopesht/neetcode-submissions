class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        def matches(s1: list, s2:list) -> bool:
            for i in range(26):
                if s1[i] != s2[i]:
                    return False
            return True
        s1Freq = [0] * 26 
        s2Freq = [0] * 26

        for i in range(len(s1)):
            s1Freq[ord(s1[i]) - ord('a')] += 1
            s2Freq[ord(s2[i]) - ord('a')] += 1
        if matches(s1Freq, s2Freq):
            return True
        l = 0
        for r in range(len(s1), len(s2)):
            s2Freq[ord(s2[r]) - ord('a')] += 1
            s2Freq[ord(s2[l]) - ord('a')] -= 1
            if matches(s1Freq, s2Freq):
                return True
            l += 1
        return False
            