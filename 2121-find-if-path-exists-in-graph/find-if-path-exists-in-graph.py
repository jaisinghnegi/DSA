class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        graph = {i:[] for i in range(n)}
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        def dfs(root,visited=None):
            if not visited:
                visited = set()
            if root == destination:
                return True
            visited.add(root)
            for i in graph[root]:
                if i not in visited:
                    if dfs(i,visited):
                        return True
            return False
        return dfs(source)