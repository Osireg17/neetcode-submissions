class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen_map = {}
        for index, value in enumerate(numbers):
            diff = target - value
            if diff in seen_map:
                return [seen_map[diff], index+1]
            seen_map[value] = index + 1

        return []