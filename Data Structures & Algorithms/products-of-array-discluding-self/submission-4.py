class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        forward_prefix_sum = [0]*len(nums)
        backward_prefix_sum = [0]*len(nums)
        res = [0]*len(nums)
        forward_prefix_sum[0] = 1
        backward_prefix_sum[-1] = 1

        for i in range(1, len(nums)):
            forward_prefix_sum[i] = forward_prefix_sum[i-1] * nums[i-1]

        for i in range(len(nums) - 2, -1, -1):
            backward_prefix_sum[i] = backward_prefix_sum[i+1] * nums[i+1]

        for i in range(len(res)):
            res[i] = forward_prefix_sum[i] * backward_prefix_sum[i]

        return res