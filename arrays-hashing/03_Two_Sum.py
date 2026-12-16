
"""In this problem my approach was to check what number we need on subtracting 1 no from target 
and then checking if that no ins in our dict or no """

"""It has Time and Space complexity of O(N)"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        for i in range(len(nums)):
            x = target - nums[i]
            if x in d:
                return [d[x],i]
            d[nums[i]]=i

