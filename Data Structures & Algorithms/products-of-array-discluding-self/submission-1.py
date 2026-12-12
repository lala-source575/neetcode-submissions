class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # creates a list of length nums and populate it with 1
        res = [1] * (len(nums))

        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        
        postfix = 1
        # first -1 is to start at the last index 
        # second -1 is to end at 0 since it is exclusive
        # third -1 is to subtract
        for i in range (len(nums) -1, -1 , -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res


        