class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        

        adj = [[] for i in range(n)]
        for u ,v in edges:
            adj[u].append(v)
            adj[v].append(u)

        ### until here adjacencey list has been created for each node 

        visit  = set()
        q = deque([(0,-1)])
        visit.add(0)

        while len(q) > 0 :
            node , parent  = q.popleft()
            ## as we have got the neighbour nodes through 
            ## adjacency list by running for loop from 1 to 1 node 
            ## now , we only need to have the BFS movement using queue 
            for neighbour in adj[node]: 

                if neighbour == parent:
                    continue

                if neighbour in visit:
                    return False

                visit.add(neighbour)
                q.append((neighbour,node))    


        return len(visit) == n
        