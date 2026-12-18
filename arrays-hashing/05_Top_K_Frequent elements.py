# Time:  O(n log n)  -> worst case when all elements are unique (sorting dominates)
# Space: O(n)        -> dictionary d + list s

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        s=[]
        for i in nums:
            d[i]=d.get(i,0)+1
        
        for i , j in d.items():
            s.append([j,i])
        s.sort()
        f=[]

        while(k>0):
            f.append(s.pop()[1])
            k-=1
        
        return f