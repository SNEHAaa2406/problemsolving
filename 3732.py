class Solution(object):
    def maxProduct(self, nums):
        nums.sort()

        a = nums[0]
        b = nums[1]
        c = nums[-2]
        d = nums[-1]

        return max(a*b*100000, c*d*100000, a*d*(-100000))