class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        l=0
        f=len(nums)-1
        while(l<=f):
            mid=(l+f)//2

            if nums[mid]>target:
                f=mid-1
            elif nums[mid]<target:
                l=mid+1
            else:
                return mid
        
        return l
