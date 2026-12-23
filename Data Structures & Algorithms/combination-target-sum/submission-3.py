class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n=len(nums)
        res,sol=[],[]
        #check the frequency condition in the base case?
        #for loop when you want to get every possible combination
        #no loop otherwise, its not necessary
        def backtrack(i,cur,total):
            if(total==target):
                res.append(cur[:])
                return
            if(i>=len(nums) or total>target):
                return

            cur.append(nums[i])
            backtrack(i,cur,total+nums[i])
            cur.pop()
            backtrack(i+1,cur,total)
            #for each iteration, append every possible combination of number
            #basically we js finna do this until we get the sol equal to the target
            
             
        backtrack(0,[],0)

        return res
