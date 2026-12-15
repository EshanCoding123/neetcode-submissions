class Solution:
    def findMin(self, nums: List[int]) -> int:
        #any element less than the last element of the array is part of the sorted section
        #any element greater than the last element of the array is part of unsorted section
        left=0
        right=len(nums)-1
        mid=0
        prev=0
        while(left<right):
            mid=(left+right)//2
            last=nums[len(nums)-1]
            if(nums[mid]<last):
                right=mid
            else: #nums[mid]>=last element
                left=mid+1
        return nums[left]
        
            