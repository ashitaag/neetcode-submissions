from collections import deque
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        odd = [0 for _ in range(len(graph))]

        def bfs(i):
            if odd[i]:
                return True
            q = deque()
            q.append(i)
            odd[i] = -1
            while q:
                curr = q.popleft()
                for nei in graph[curr]:
                    if odd[nei] and odd[nei] == odd[curr]:
                        return False
                    elif not odd[nei]:
                        q.append(nei)
                        odd[nei] = -1 * odd[curr]
            return True
        
        for i in range(len(graph)):
            if not bfs(i):
                return False
        return True
        
