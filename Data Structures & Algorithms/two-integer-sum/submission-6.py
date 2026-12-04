class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for index, num in enumerate(nums):
            match = target - num
            
            if match in map:
                return [map[match], index]
            map[num] = index        