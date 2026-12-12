class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        if dividend==-2**31 and divisor==-1:
            return 2**31-1
        if dividend==-2**31 and divisor==1:
            return -2**31

        dd=abs(dividend)
        dv=abs(divisor)

        ans=0
        while dv<=dd:
            sum=dv
            count=1
            while sum<=dd-sum:
                sum+=sum
                count+=count
            ans+=count
            dd-=sum
        
        if (dividend<0 and divisor>0) or (dividend>0 and divisor<0):
            return -ans
        return ans