# Intuition
"""At first i thought of looping once with  i and then nested loop with i+1
 it would work as brute force but with hig time and space complexity then i thought of storing value in a 
 set and comparing 
"""


# Approach
"""in my approach i craeted a empty set and then check if set contains the element i from nums
if yes then return True else add the element and continue until we loop through all elements 
and if we dont find a duplicate then return false
"""

# Complexity
# - Time complexity:
"""in worst case it has time complexity of O(N) in best it is O(1)"""


# - Space complexity:
"""Similarly in worst case it stores all N elements hence a space complexity of O(N)"""


# Code

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        a=set()
        for i in nums:
            if i in a:
                return True
            a.add(i)
        return False
