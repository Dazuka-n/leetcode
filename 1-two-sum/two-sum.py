class Solution(object):
    def twoSum(self, nums, target):
        for i,num in enumerate(nums) :
            complement = target - num
            print(complement)
            if complement in nums and nums.index(complement) != i :
                j = nums.index(complement)
                return i,j
            else :
                continue

            
        