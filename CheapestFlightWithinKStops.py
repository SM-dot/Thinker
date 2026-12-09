# Leetcode Problem: 787. Cheapest Flights Within K Stops
# Link: https://leetcode.com/problems/cheapest-flights-within-k-stops/
# Category: Graphs, BFS, Dijkstra's Algorithm

class Solution:
    '''
    Time Complexity: O(E + VlogV) where E is the number of edges and V is the number of vertices in the graph.
    Space Complexity: O(V + E) for the adjacency list and the distances array.
    '''
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        distances = [float('inf')] * n 
        q = deque()
        q.append((src, 0))
        distances[src] = 0


        adj = defaultdict(list)

        for node, u, w in flights: 
            adj[node].append((u, w))
    
        level = 0
        while q: 
            z = len(q)
            if level == k + 1:
                break 
            for _ in range(z):
                node, d = q.popleft()

                for nextNode, w in adj[node]:
                    newD = d + w
                    if newD < distances[nextNode]:
                        q.append((nextNode, newD))
                        distances[nextNode] = newD
            level += 1
        
        if distances[dst] == float('inf'):
            return -1 
        return distances[dst]
