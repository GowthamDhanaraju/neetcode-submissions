class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]

        def dfs(i,clist,total):
            if total==target:
                res.append(clist.copy())
                return
            if i>=len(nums) or total>target:
                return
            
            clist.append(nums[i])
            dfs(i,clist,total+nums[i])
            clist.pop()
            dfs(i+1,clist,total)
        dfs(0,[],0)
        return res