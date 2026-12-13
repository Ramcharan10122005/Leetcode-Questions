class Solution:
    def replaceDigits(self, s: str) -> str:
        ans=""
        for i,ch in enumerate(s):
            if i%2==0:
                ans+=ch
            else:
                ans+=chr(ord(s[i-1])+int(s[i]))
        return ans
