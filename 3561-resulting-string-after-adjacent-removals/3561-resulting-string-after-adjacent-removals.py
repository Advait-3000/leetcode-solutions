class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        for i in s:
            if stack:
                if abs(ord(i)-ord(stack[-1]))==1 or (i=='a' and stack[-1]=='z') or (i=='z' and stack[-1]=='a'):stack.pop()
                else:stack.append(i)
            else:stack.append(i)
        return "".join(stack)