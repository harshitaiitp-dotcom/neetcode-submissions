from collections import defaultdict
import math


class Solution:
    def interchangeableRectangles(self, rectangles: list[list[int]]) -> int:
        ratio_count = defaultdict(int)
        pairs = 0

        for w, h in rectangles:
            g = math.gcd(w, h)
            ratio = (w // g, h // g)
            pairs += ratio_count[ratio]
            ratio_count[ratio] += 1

        return pairs