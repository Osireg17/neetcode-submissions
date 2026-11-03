class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result, current = [], []


        def dfs(index):
            #1. check if index == length of nums
            if index == len(nums):
                result.append(current.copy())
                return

            for i in range(len(nums)):
                if nums[i] in current:
                    continue
                current.append(nums[i])
                dfs(index+1)
                current.pop()


        dfs(0)
        return result