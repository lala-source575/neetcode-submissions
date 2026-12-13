class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mySet = set(nums)
        res = 0
        start = 0
        for i in mySet: 
            streak = 1
            if i - 1 not in mySet:
                start = i
        
                while (start + 1 in mySet):
                    streak += 1

                    start = start + 1
                # Compare res and streak, whichever is larger becomes new res
                res = max(res, streak)

        return res