class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        arr=[0]*(n+1)
        for f,l,s in bookings:
            arr[f-1]+=s
            arr[l]-=s
        for i in range(1,len(arr)):
            arr[i]=arr[i]+arr[i-1]
        return arr[:n]