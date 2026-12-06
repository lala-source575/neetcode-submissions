class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        checked = {}

        for i, j in enumerate(nums):
            diff = target - j
            if diff in checked:
                # making the number we want to find the key makes lookup O(1)
                return [checked[diff], i]
            else: 
                checked[j] = i

        return []