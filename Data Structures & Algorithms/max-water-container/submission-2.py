class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        maximum=None
        while(left<right):
            area=min(heights[left],heights[right])*(right-left)
            if(maximum==None or area>maximum):
                maximum=area
            
            if(min(heights[left],heights[right])==heights[left]):
                left+=1
            else:
                right-=1
        return maximum
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     #if right>left
            #left=right
            #right+=1 on each iteration