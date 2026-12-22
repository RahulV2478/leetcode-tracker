# Last updated: 12/22/2026, 10:19:37 AM
1class Solution:
2    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
3        adj = defaultdict(list)
4        final = []
5        for idx in range(len(accounts)):
6            print(accounts[idx])
7            first_account = accounts[idx][1]
8            for acc_idx in range(2, len(accounts[idx])):
9                adj[first_account].append(accounts[idx][acc_idx])
10                adj[accounts[idx][acc_idx]].append(first_account)
11        print(adj)
12
13        visited = set()
14        for idx, account in enumerate(accounts):
15            result = []
16            result.append(account[0])
17            def dfs(email, result):
18                if email in visited:
19                    return
20                visited.add(email)
21                result.append(email)
22                for edge in adj[email]:
23                    print(edge)
24                    dfs(edge, result)
25                return
26            print(account[1] + "*****")
27            dfs(account[1], result)
28            if len(result) > 1:
29                final.append(result)
30        for connection in final:
31            connection[1 :] = sorted(connection[1 : ])
32        return final
33
34
35
36            
37            
38