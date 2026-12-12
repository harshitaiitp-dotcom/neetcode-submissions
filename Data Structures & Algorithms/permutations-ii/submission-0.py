from collections import Counter
from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res: List[List[int]] = []
        counts = Counter(nums)
        path: List[int] = []

        def backtrack() -> None:
            if len(path) == len(nums):
                res.append(path.copy())
                return

            for num in counts:
                if counts[num] > 0:
                    counts[num] -= 1
                    path.append(num)

                    backtrack()

                    path.pop()
                    counts[num] += 1

        backtrack()
        return res