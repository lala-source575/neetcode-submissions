class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # mapping value to index
        res = {}

        for index, value in enumerate(nums):
            diff = target - value

            #since diff is in res, diff came before index
            if diff in res and index != res[diff]:
                return [res[diff], index]
            res[value] = index

        