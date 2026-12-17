"""It has a Time Complexity: O(N. K log K) and space complexity is O(N.K)
we are sorting every word and appending it as a list to its sorted version"""

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a = defaultdict(list)

        for i in strs:
            s="".join(sorted(i))
            a[s].append(i)
        return list(a.values())