class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        ans=[0]*1001
        for n,f,t in trips:
            ans[f]+=n
            ans[t]-=n
        for i in range(1001):
            ans[i]=ans[i]+ans[i-1]
            if ans[i]>capacity:
                return False
        return True