class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        nums.sort()
        low, high = 0, nums[-1] - nums[0]

        def count_pairs_le(max_dist: int) -> int:
            count = 0
            left = 0
            for right in range(len(nums)):
                while nums[right] - nums[left] > max_dist:
                    left += 1
                count += right - left
            return count

        while low < high:
            mid = (low + high) // 2
            if count_pairs_le(mid) >= k:
                high = mid
            else:
                low = mid + 1

        return low