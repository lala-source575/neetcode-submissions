class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        frequencyMapS = defaultdict(int)
        frequencyMapT = defaultdict(int)

        for i in range (len(s)):
            frequencyMapS[s[i]] += 1
            frequencyMapT[t[i]] += 1

        return frequencyMapS == frequencyMapT


        