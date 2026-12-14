class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        c=nums.copy()
        nums.sort()
        l=0
        r=len(nums)-1
        x=[]
        while nums[l]<nums[r]:
            if nums[l]+nums[r]==target:
                break
            elif nums[l]+nums[r]>target:
                r=r-1
            else:
                l=l+1
        for i in range(len(c)):
            if c[i]==nums[l]:
                x.append(i)
            elif c[i]==nums[r]:
                x.append(i)
        return x





