from collections import deque
from typing import List

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adj = []
        for i in range(n):
            adj.append([])

        # Missing line added here
        visited = [False] * n

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def bfs(node):
            q = deque([node])
            visited[node] = True

            while q:
                cur = q.popleft()

                for nei in adj[cur]:
                    if visited[nei] == False:
                        visited[nei] = True
                        q.append(nei)

        res = 0

        for node in range(n):
            if visited[node] == False:
                bfs(node)
                res += 1

        return res                       



        