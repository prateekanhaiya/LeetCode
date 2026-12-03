
from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(m)]

        itemIndegree = [0] * n
        groupIndegree = [0] * m

        groupEdges = set()

        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    edge = (group[prev], group[i])

                    if edge not in groupEdges:
                        groupEdges.add(edge)
                        groupGraph[group[prev]].append(group[i])
                        groupIndegree[group[i]] += 1

        def topoSort(graph, indegree):
            queue = deque(
                i for i in range(len(indegree))
                if indegree[i] == 0
            )

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return result if len(result) == len(indegree) else []

        groupOrder = topoSort(groupGraph, groupIndegree)

        if not groupOrder:
            return []

        itemOrder = topoSort(itemGraph, itemIndegree)

        if not itemOrder:
            return []

        groupItems = [[] for _ in range(m)]

        for item in itemOrder:
            groupItems[group[item]].append(item)

        answer = []

        for g in groupOrder:
            answer.extend(groupItems[g])

        return answer
