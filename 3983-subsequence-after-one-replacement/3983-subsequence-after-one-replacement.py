class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n,m=len(s),len(t)
        if n>m:return False
        j=0
        pref=[]
        for i in s:
            while j<m and t[j]!=i:
                j+=1
            pref.append(j)
            if j<m:j+=1
        j=m-1
        suff=[]
        for i in s[::-1]:
            while j>-1 and t[j]!=i:
                j-=1
            suff.append(j)
            if j>-1:j-=1
        suff.reverse()
        for k in range(n):
            leftBound=-1 if k==0 else pref[k-1]
            rightBound=m if k==n-1 else suff[k+1]
            if leftBound<m and rightBound>-1 and leftBound+1<rightBound:return True
        return False