from collections import deque
from typing import List

class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:

        # Block 1: Base case
        if n <= 2:
            return list(range(n))

        # Block 2: Construct adjacency list
        adj = [[] for i in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        # Block 3: Initialize queue and edge count array
        q = deque()
        edge_cnt = [0] * n

        for node in range(n):

            edge_cnt[node] = len(adj[node])

            if edge_cnt[node] == 1:
                q.append(node)

        # Block 4: BFS leaf trimming
        while n > 2:

            for _ in range(len(q)):

                node = q.popleft()
                n = n - 1

                for nei in adj[node]:

                    edge_cnt[nei] -= 1

                    if edge_cnt[nei] == 1:
                        q.append(nei)

        # Block 5: Return central nodes
        return list(q)





        








        


        
        