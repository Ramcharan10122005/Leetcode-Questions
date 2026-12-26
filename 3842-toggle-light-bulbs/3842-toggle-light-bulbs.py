class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        temp=[0]*101
        for b in bulbs:
            if temp[b]==1:
                temp[b]=0
            else:
                temp[b]=1
        ans=[]
        for i in range(101):
            if temp[i]==1:
                ans.append(i)
        return ans