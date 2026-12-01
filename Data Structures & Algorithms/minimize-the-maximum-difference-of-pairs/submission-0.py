from typing import List


class Solution:

  def minimizeMax(self, nums: List[int], p: int) -> int:
    if p == 0:
      return 0

    nums.sort()
    n = len(nums)

    def can_form_pairs(max_diff: int) -> bool:
      pairs = 0
      i = 0
      while i < n - 1:
        if nums[i + 1] - nums[i] <= max_diff:
          pairs += 1
          if pairs >= p:
            return True
          i += 2
        else:
          i += 1
      return pairs >= p

    low, high = 0, nums[-1] - nums[0]
    while low < high:
      mid = low + (high - low) // 2
      if can_form_pairs(mid):
        high = mid
      else:
        low = mid + 1

    return low