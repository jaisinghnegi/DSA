class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        res = []
        counts = Counter(nums)
        top_k = counts.most_common(k)
        for i in top_k:
            res.append(i[0])
        return res
