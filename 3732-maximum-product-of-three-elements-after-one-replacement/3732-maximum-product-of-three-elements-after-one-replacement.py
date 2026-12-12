class Solution:
    def maxProduct(self, nums: List[int]) -> int:
      nums.sort()
      max_val=float('-inf')
      max_val=max(max_val,abs(nums[0]*nums[1]),abs(nums[-1]*nums[-2]),abs(nums[0]*nums[-1]))
      return max_val*10**5