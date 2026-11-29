import heapq
from typing import List


class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        min_heap = []
        current_max = float("-inf")

        # Initialize the heap with the first element of each list
        for i, lst in enumerate(nums):
            val = lst[0]
            heapq.heappush(min_heap, (val, i, 0))
            if val > current_max:
                current_max = val

        best_start = min_heap[0][0]
        best_end = current_max

        while min_heap:
            current_min, list_idx, elem_idx = heapq.heappop(min_heap)

            # Update best range if smaller width, or equal width with smaller start
            if (current_max - current_min < best_end - best_start) or (
                current_max - current_min == best_end - best_start
                and current_min < best_start
            ):
                best_start, best_end = current_min, current_max

            # If this list has no more elements, we cannot cover all k lists anymore
            if elem_idx + 1 == len(nums[list_idx]):
                break

            next_val = nums[list_idx][elem_idx + 1]
            heapq.heappush(min_heap, (next_val, list_idx, elem_idx + 1))
            if next_val > current_max:
                current_max = next_val

        return [best_start, best_end]