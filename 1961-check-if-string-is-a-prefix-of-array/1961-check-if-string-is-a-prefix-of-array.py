class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ans=""
        for ch in words:
            ans+=ch
            if ans==s:
                return True
        return False