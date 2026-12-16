class Solution:
    #if base condition: results.append(copy_of_solution)
    #return


    #for choice in choices:
    #if violates_constraints:
    #continue
    #
    #
    #make choice
    #backtrack
    #undo choice
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        res,sol=[],[]
        def backtrack(i):
            if(i==n):
                res.append(sol[:]) #sol[:] is a copy of sol, add a copy of it
                return
            
            #dont pick nums[i]
            backtrack(i+1)

            #pick nums[i]
            sol.append(nums[i])
            backtrack(i+1)
            sol.pop()
        backtrack(0)
        return res

