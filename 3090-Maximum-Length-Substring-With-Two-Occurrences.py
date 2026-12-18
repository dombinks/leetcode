class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        longest = 0
        substr = {}
        substr[s[0]] = 1 if s[0] not in substr.keys() else substr[s[0]] + 1
        substr[s[1]] = 1 if s[1] not in substr.keys() else substr[s[1]] + 1

        i = 0
        j = 2

        while j < len(s):
            if s[j] in substr.keys() and substr[s[j]] == 2:
                longest = max(longest, j - i)
                while s[i] != s[j]:
                    substr[s[i]] -= 1
                    if substr[s[i]] == 0:
                        substr.pop(s[i])
                    i += 1

                substr[s[i]] -= 1
                if substr[s[i]] == 0:
                    substr.pop(s[i])
                i += 1

            substr[s[j]] = 1 if s[j] not in substr.keys() else substr[s[j]] + 1

            j += 1

        longest = max(longest, j - i)

        return longest
