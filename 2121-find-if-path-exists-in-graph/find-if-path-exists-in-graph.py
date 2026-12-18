class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        p = list(range(n))
        def dfs(x):
            while p[x]!=x:
                p[x]=p[p[x]]
                x = p[x]
            return x
        for a,b in edges:
            p[dfs(a)]=dfs(b)
        return dfs(source) == dfs(destination)