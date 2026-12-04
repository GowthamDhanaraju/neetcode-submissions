class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        x=set(nums)
        longest=0

        for i in x:
            if i-1 not in x:
                curr=i
                c=1

                while curr+1 in x:
                    c+=1
                    curr+=1
                
                longest=max(longest,c)
        return longest

        