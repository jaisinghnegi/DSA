class Solution:
    def frequencySort(self, s: str) -> str:
        d = Counter(s)
        ans =""
        for n in sorted(set(d.values()),reverse= True):
            for c in d:
                if d[c] == n:
                    ans += c*n
        return ans