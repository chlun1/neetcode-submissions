class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels = {"a", "e", "i", "o", "u"}
        prefix = [0] * len(words)
        prefix[0] = int(words[0][0] in vowels and words[0][-1] in vowels)
                                
        for i in range(1, len(words)):
            word = words[i]
            prefix[i] = prefix[i - 1] + (word[0] in vowels and word[-1] in vowels)

        res = [0] * len(queries)

        for i, (l, r) in enumerate(queries):
            res[i] = prefix[r]
            res[i] -= prefix[l - 1] if l > 0 else 0

        return res
