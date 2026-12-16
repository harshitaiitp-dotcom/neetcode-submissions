from collections import defaultdict
from typing import List


class Solution:

  def subarraySum(self, nums: List[int], k: int) -> int:
    count_map = defaultdict(int)
    count_map[0] = 1

    prefix_sum = 0
    ans = 0

    for num in nums:
      prefix_sum += num
      ans += count_map[prefix_sum - k]
      count_map[prefix_sum] += 1

    return ans