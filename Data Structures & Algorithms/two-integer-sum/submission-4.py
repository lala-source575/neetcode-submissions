class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # mapping value to index
        res = {}

        for index, value in enumerate(nums):
            diff = target - value

            if diff not in res: 
                res[value] = index
            
            if diff in res and index != res[diff]:
                return [res[diff], index]

        