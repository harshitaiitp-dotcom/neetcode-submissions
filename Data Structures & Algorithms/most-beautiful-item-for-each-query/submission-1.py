from bisect import bisect_right
from typing import List


class Solution:

  def maximumBeauty(
      self, items: List[List[int]], queries: List[int]
  ) -> List[int]:
    # Sort items by price ascending
    items.sort(key=lambda x: x[0])

    # Build parallel lists of prices and running max beauty
    prices = []
    max_beauties = []
    curr_max = 0

    for price, beauty in items:
      curr_max = max(curr_max, beauty)
      prices.append(price)
      max_beauties.append(curr_max)

    ans = []
    for q in queries:
      # Count of items with price <= q
      idx = bisect_right(prices, q)
      if idx == 0:
        ans.append(0)
      else:
        ans.append(max_beauties[idx - 1])

    return ans