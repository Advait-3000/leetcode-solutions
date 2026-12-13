class Solution:
    def replaceDigits(self, s: str) -> str:
        nums='0123456789'
        for i, ch in enumerate(s):
            if ch in nums:s=s[:i]+chr(ord(s[i-1])+int(ch))+s[i+1:]
        return s