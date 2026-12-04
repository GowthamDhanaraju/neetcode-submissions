class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm={}
        for i,x in enumerate(nums):
            r=target-x
            if r in hm:
                return [hm[r],i]
                break
            hm[x]=i
        return None