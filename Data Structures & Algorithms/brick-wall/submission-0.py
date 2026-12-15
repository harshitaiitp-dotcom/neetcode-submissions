from collections import defaultdict
from typing import List


class Solution:

  def leastBricks(self, wall: List[List[int]]) -> int:
    edge_count = defaultdict(int)
    max_edges = 0

    for row in wall:
      pos = 0
      # Exclude the last brick so we don't count the outer right wall edge
      for brick in row[:-1]:
        pos += brick
        edge_count[pos] += 1
        if edge_count[pos] > max_edges:
          max_edges = edge_count[pos]

    return len(wall) - max_edges