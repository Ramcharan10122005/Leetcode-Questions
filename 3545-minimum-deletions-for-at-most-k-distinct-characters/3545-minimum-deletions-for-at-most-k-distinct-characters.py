class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count=defaultdict(int)
        for ch in s:
            count[ch]+=1
        sorted_chars=sorted(count.items(),key=lambda item:item[1])
        if len(sorted_chars) <=k:
            return 0
        ans=0
        n=len(sorted_chars)
        for i in range(n-k):
            ans+=sorted_chars[i][1]
        return ans
        