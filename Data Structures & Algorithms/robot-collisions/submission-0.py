from typing import List


class Solution:

  def survivedRobotsHealths(
      self, positions: List[int], healths: List[int], directions: str
  ) -> List[int]:
    n = len(positions)
    order = sorted(range(n), key=lambda i: positions[i])
    stack: List[int] = []  # indices of surviving 'R' robots in sorted-position order

    for i in order:
      if directions[i] == "R":
        stack.append(i)
      else:
        while stack and healths[i] > 0:
          top = stack[-1]
          if healths[top] < healths[i]:
            stack.pop()
            healths[top] = 0
            healths[i] -= 1
          elif healths[top] > healths[i]:
            healths[top] -= 1
            healths[i] = 0
          else:
            stack.pop()
            healths[top] = 0
            healths[i] = 0

    return [h for h in healths if h > 0]