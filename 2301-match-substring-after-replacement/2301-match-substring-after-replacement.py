class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed=defaultdict(set)
        for newChar, oldChar in mappings:
            allowed[oldChar].add(newChar)
        n,m=len(s),len(sub)
        for i in range(n-m+1):
            match=True
            for j in range(m):
                s_char=s[i+j]
                sub_char=sub[j]
                if s_char!=sub_char and sub_char not in allowed[s_char]:
                    match=False
                    break
            if match:return True
        return False