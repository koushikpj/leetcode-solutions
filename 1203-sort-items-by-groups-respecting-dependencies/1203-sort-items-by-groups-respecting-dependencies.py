from collections import deque
class Solution:
    def topoSort(self, adj, indegree):
        n = len(adj)
        q = deque()
        order = []
        indegree = indegree.copy()
        for i in range(n):
            if indegree[i] == 0:q.append(i)
        while q:
            curr = q.popleft()
            order.append(curr)
            for neighbour in adj[curr]:
                indegree[neighbour] -= 1
                if indegree[neighbour] == 0:q.append(neighbour)
        if len(order) != n:return []
        return order
    def sortItems(self, n, m, group,beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        itemAdj = [[] for i in range(n)]
        itemIndegree = [0] * n
        groupAdj = [[] for i in range(m)]
        groupIndegree = [0] * m
        for item in range(n):
            for prevItem in beforeItems[item]:
                itemAdj[prevItem].append(item)
                itemIndegree[item] += 1
                prevGroup = group[prevItem]
                currGroup = group[item]
                if prevGroup != currGroup:groupAdj[prevGroup].append(currGroup)
        for g in range(m):groupAdj[g] = sorted(set(groupAdj[g]))
        for g in range(m):
            for nextGroup in groupAdj[g]:groupIndegree[nextGroup] += 1
        groupOrder = self.topoSort(groupAdj, groupIndegree)
        if not groupOrder:return []
        itemOrder = self.topoSort(itemAdj, itemIndegree)
        if not itemOrder:return []
        groupItems = [[] for i in range(m)]
        for item in itemOrder:groupItems[group[item]].append(item)
        ans = []
        for g in groupOrder:
            for item in groupItems[g]:ans.append(item)
        return ans