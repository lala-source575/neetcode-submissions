class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checked = []
        for i in range(len(nums)):
            if nums[i] in checked:
                return True
            else:
                checked.append(nums[i])
        return False