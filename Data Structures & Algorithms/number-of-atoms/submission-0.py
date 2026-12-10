from collections import defaultdict


class Solution:
    def countOfAtoms(self, formula: str) -> str:
        n = len(formula)
        stack: list[dict[str, int]] = [defaultdict(int)]
        i = 0

        while i < n:
            ch = formula[i]

            if ch == "(":
                stack.append(defaultdict(int))
                i += 1

            elif ch == ")":
                i += 1
                start = i
                while i < n and formula[i].isdigit():
                    i += 1
                mult = int(formula[start:i]) if start < i else 1

                top = stack.pop()
                for elem, cnt in top.items():
                    stack[-1][elem] += cnt * mult

            else:
                # Parse element name: one uppercase letter + zero or more lowercase letters
                start = i
                i += 1
                while i < n and formula[i].islower():
                    i += 1
                elem = formula[start:i]

                # Parse optional count
                num_start = i
                while i < n and formula[i].isdigit():
                    i += 1
                cnt = int(formula[num_start:i]) if num_start < i else 1

                stack[-1][elem] += cnt

        counts = stack[-1]
        return "".join(
            f"{elem}{cnt if cnt > 1 else ''}"
            for elem in sorted(counts.keys())
            for cnt in (counts[elem],)
        )