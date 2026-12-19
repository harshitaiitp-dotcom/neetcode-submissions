from typing import List


class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        total = sum(nums)
        target = total % p
        if target == 0:
            return 0

        last_idx = {0: -1}
        prefix = 0
        min_len = len(nums)

        for i, num in enumerate(nums):
            prefix = (prefix + num) % p
            need = (prefix - target + p) % p

            if need in last_idx:
                min_len = min(min_len, i - last_idx[need])

            last_idx[prefix] = i

        return min_len if min_len < len(nums) else -1