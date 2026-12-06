class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        arrS = list(s)
        arrS.sort()
        arrT = list(t)
        arrT.sort()

        return arrS == arrT






        