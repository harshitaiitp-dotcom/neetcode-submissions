import bisect
from typing import List


class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()
        res: List[List[str]] = []
        prefix = ""
        start = 0
        n = len(products)

        for ch in searchWord:
            prefix += ch
            start = bisect.bisect_left(products, prefix, lo=start)

            suggestions: List[str] = []
            for i in range(start, min(start + 3, n)):
                if products[i].startswith(prefix):
                    suggestions.append(products[i])
                else:
                    break
            res.append(suggestions)

        return res