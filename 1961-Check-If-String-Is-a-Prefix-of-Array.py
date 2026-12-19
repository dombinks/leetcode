class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        return len(s) in [len("".join(words[:i])) for i in range(1, len(words)+1)] and s == "".join(words)[:len(s)]
