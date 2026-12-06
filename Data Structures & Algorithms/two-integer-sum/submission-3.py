class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range (len(nums)):
            j = target - nums[i]
            
            if j in nums:
                if nums.index(j) != i:
                    arr = [i,nums.index(j)]
                    return sorted(arr)
                else:
                    j += 1
            else:
                i += 1
        return False