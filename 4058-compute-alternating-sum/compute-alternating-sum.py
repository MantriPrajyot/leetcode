class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        x=0
        z=0
        for i in range(len(nums)):
            if i%2!=0:
                z=z+nums[i]
            else:
                x=x+nums[i]
        return x-z
        