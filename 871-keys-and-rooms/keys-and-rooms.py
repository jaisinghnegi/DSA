class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        graph = {i:rooms[i] for i in range(len(rooms))}
        visited = set()
        def dfs(room):
            visited.add(room)
            for key in graph[room]:
                if key not in visited:
                    dfs(key)
        dfs(0)
        return len(visited) == len(rooms)