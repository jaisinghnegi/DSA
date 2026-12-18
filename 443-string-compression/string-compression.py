class Solution:
    def compress(self, chars: list[str]) -> int:
        compressed = "".join(k + (str(n) if (n:= len(list(g)))>1 else '') for k,g in groupby(chars))
        chars[:] = list(compressed)
        return len(chars)