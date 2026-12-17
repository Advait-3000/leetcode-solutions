class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n=len(nums)
        if n<=2:return n
        pref=[1]*n
        suff=[1]*n
        pref[1]=2
        suff[n-2]=2
        for i in range(2,n):
            if nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:pref[i]=pref[i-1]+1
            else:pref[i]=2
        for i in range(n-3,-1,-1):
            if nums[i+1]-nums[i]==nums[i+2]-nums[i+1]:suff[i]=suff[i+1]+1
            else:suff[i]=2
        ans=max(max(pref), suff[1]+1,pref[n-2]+1)
        for i in range(1,n-1):
            ans=max(ans,pref[i-1]+1,suff[i+1]+1)
            diff=nums[i+1]-nums[i-1]
            if diff%2==0:
                d=diff//2
                left=(i==1) or (nums[i-1]-nums[i-2]==d)
                right=(i==n-2) or (nums[i+2]-nums[i+1]==d)
                if left and right:ans=max(ans,pref[i-1]+1+suff[i+1])
                elif left:ans=max(ans,pref[i-1]+2)
                elif right:ans=max(ans,suff[i+1]+2)
        return ans