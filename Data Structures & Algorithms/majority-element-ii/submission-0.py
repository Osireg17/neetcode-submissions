from collections import Counter
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        nums_maps = Counter(nums)
        # but this might be a float number, so we need to use float division
        threshold = len(nums) / 3
        return [num for num, count in nums_maps.items() if float(count) > float(threshold)]