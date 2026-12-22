# Last updated: 12/22/2026, 10:20:41 AM
1class Solution:
2    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
3        adj = defaultdict(list)
4        final = []
5        for idx in range(len(accounts)):
6            first_account = accounts[idx][1]
7            for acc_idx in range(2, len(accounts[idx])):
8                adj[first_account].append(accounts[idx][acc_idx])
9                adj[accounts[idx][acc_idx]].append(first_account)
10        visited = set()
11        for idx, account in enumerate(accounts):
12            result = []
13            result.append(account[0])
14            def dfs(email, result):
15                if email in visited:
16                    return
17                visited.add(email)
18                result.append(email)
19                for edge in adj[email]:
20                    dfs(edge, result)
21                return
22            dfs(account[1], result)
23            if len(result) > 1:
24                result[1 : ] = sorted(result[1 : ])
25                final.append(result)
26        return final
27
28
29
30            
31            
32