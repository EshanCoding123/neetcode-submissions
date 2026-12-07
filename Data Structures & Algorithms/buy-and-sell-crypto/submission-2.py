class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if(len(prices)==0):
            return 0
        
        maxProfit=0
        left=0
        right=1
        while(right<len(prices)):
            if(prices[left]<prices[right]):
                profit=prices[right]-prices[left]
                if(profit>maxProfit):
                    maxProfit=profit
            else:
                left=right
            right+=1
            
        return maxProfit
            