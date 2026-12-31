class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        visit=set()
        for u,v in edges:
            if u in visit:
                return u
            elif v in visit:
                return v
            visit.add(v)
            visit.add(u)
        