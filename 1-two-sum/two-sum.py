from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Store key-value pairs as: {number: index}
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            # Check if the required complement has already been seen
            if complement in seen:
                return [seen[complement], i]

            # Otherwise, store the current number and its index
            seen[num] = i

        return []
