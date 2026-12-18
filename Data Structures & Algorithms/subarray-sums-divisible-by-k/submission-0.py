from collections import defaultdict
from typing import List

class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        rem_count = defaultdict(int)
        rem_count[0] = 1

        prefix_sum = 0
        ans = 0

        for num in nums:
            prefix_sum += num
            rem = prefix_sum % k
            ans += rem_count[rem]
            rem_count[rem] += 1

        return ans