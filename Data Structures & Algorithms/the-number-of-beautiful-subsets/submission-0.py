from collections import defaultdict
from typing import List


class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        nums.sort()
        freq = defaultdict(int)

        def backtrack(idx: int) -> int:
            if idx == len(nums):
                return 1

            # Choice 1: skip nums[idx]
            total = backtrack(idx + 1)

            # Choice 2: pick nums[idx] if no conflicting element is already chosen
            val = nums[idx]
            if freq[val - k] == 0:
                freq[val] += 1
                total += backtrack(idx + 1)
                freq[val] -= 1

            return total

        # Subtract 1 for the empty subset
        return backtrack(0) - 1