#Apprroach
"""in this problem my approach was to compare all words by storing them in a dict with
 no of times they have repeated then subtracting no of times the word repeats in 2nd sentence 
 if it doesnt then return false 
"""
#Space and time complexity 
"""in worst case it has to iterate over all items hence time compplexity is O(N) and in best case O(1)
space complexity is O(1) as i only used 1 dict 
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        c = {}
        for i in s:
            c[i] = c.get(i, 0) + 1
        for i in t:
            if c.get(i, 0) == 0:
                return False
            c[i] -= 1
        return True
