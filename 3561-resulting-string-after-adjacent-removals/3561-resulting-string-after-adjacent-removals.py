class Solution:
    def resultingString(self, s: str) -> str:
        if not s:
            return ""
        stack = []
        stack.append(s[0])
        i = 1
        while i < len(s):
            if stack and (
                abs(ord(stack[-1]) - ord(s[i])) == 1
                or abs(ord(stack[-1]) - ord(s[i])) == 25
            ):
                stack.pop()
            else:
                stack.append(s[i])
            i += 1
        ans = ""
        while stack:
            ans = stack[-1] + ans
            stack.pop()
        return ans
