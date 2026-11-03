class Solution:
    def jump(self, nums: List[int]) -> int:
        '''
        j is the number of jumps you can do
        
        
        '''
        jumps = 0
        furthest = 0
        current_end = 0
        for index in range(len(nums)-1):
            furthest = max(furthest, index + nums[index])
            if index == current_end:
                current_end = furthest
                jumps += 1
        return jumps