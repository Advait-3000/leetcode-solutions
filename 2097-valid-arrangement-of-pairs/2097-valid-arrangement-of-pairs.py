class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj=defaultdict(list)
        degree=defaultdict(int)
        for u,v in pairs:
            adj[u].append(v)
            degree[u]+=1
            degree[v]-=1
        start=pairs[0][0]
        for node,diff in degree.items():
            if diff==1:
                start=node
                break
        stack=[start]
        order=[]
        while stack:
            u=stack[-1]
            if adj[u]:stack.append(adj[u].pop())
            else:order.append(stack.pop())
        order.reverse()
        return [[order[i],order[i+1]] for i in range(len(order)-1)]