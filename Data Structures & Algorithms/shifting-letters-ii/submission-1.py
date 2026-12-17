import string


class Solution:
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        alp = string.ascii_lowercase
        char_to_idx = {c: i for i, c in enumerate(alp)}
        diff = [0] * len(s)

        for start, end, delta in shifts:
            if delta == 0:
                delta = -1

            diff[start] += delta
            if end + 1 < len(diff):
                diff[end + 1] -= delta

        for i in range(1, len(diff)):
            diff[i] = diff[i - 1] + diff[i]

        return "".join([
            alp[(char_to_idx[c] + diff[i]) % 26]
            for i, c in enumerate(s)
        ])
