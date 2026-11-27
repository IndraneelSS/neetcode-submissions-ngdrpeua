class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts) # counts the number of accounts in the inner list
        emailIdx = {} #emailIdx is a dictionary used to assign a unique numerical index (node ID) to each unique email address.

        emails  = [] #The emails list is used to store all unique email addresses from the entire accounts array.

        emailToAcc = {} # Key: Email index / Node ID (m) Value: Account index (accId) where the email was first encountered.

        m = 0 
        for accId , a in enumerate(accounts):
        # Each pair contains two elements: an integer and a list.
            for i in range(1,len(a)):
                email = a[i]
                if email in emailIdx:
                    continue
                emails.append(email)
                emailIdx[email] = m
                emailToAcc[m] = accId
                m += 1

        adj = [[] for _ in range(m)] 
        for a in accounts:
            for i in range(2,len(a)):
                id1 = emailIdx[a[i]]
                id2 = emailIdx[a[i-1]]
                adj[id1].append(id2)
                adj[id2].append(id1) 

        emailGroupId = defaultdict(list)
        visited = [False] * m
        def dfs(node,accId):
            visited[node] = True
            emailGroupId[accId].append(emails[node])
            for nei in adj[node]:
                if not visited[nei]:
                    dfs(nei,accId)

        for i in range(m):
            if not visited[i]:
                dfs(i,emailToAcc[i])


        
        res = []
        for accId in emailGroupId:
            name = accounts[accId][0]
            res.append([name]+ sorted(emailGroupId[accId]))
        
        return res

        












        