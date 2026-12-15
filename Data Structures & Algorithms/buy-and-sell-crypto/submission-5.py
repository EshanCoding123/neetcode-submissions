class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if(len(prices)<=1):
            return 0
        
        left=0
        right=1
        maximum=0
        while(right<len(prices)):
            profit=prices[right]-prices[left]
            if(prices[right]<prices[left]):
                left=right
                right+=1
            else:
                if(profit>maximum):
                    maximum=profit
                right+=1
        return maximum



            