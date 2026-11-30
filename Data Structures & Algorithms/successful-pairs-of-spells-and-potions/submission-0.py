from bisect import bisect_left
from typing import List


class Solution:

  def successfulPairs(
      self, spells: List[int], potions: List[int], success: int
  ) -> List[int]:
    potions.sort()
    n = len(potions)
    result = []

    for s in spells:
      # Minimum potion strength needed for spell s
      min_potion = (success + s - 1) // s
      idx = bisect_left(potions, min_potion)
      result.append(n - idx)

    return result