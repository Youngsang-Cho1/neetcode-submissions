from collections import defaultdict
import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for node, neighbor, weight in flights:
            graph[node].append((neighbor, weight))
        
        distances = [([float('inf')] * (k+1)) for _ in range(n)] 
        for i in range(k):
            distances[src][i] = 0

        minheap = [(0, -1, src)] # dist, ith, node

        while minheap:
            dist, ith, node = heapq.heappop(minheap)
            #print(dist, ith, node)

            if distances[node][ith] < dist or ith >= k:
                continue

            for neighbor, weight in graph[node]:
                added_dist = dist + weight
                if distances[neighbor][ith + 1] > added_dist:
                    distances[neighbor][ith + 1] = added_dist
                    heapq.heappush(minheap, (added_dist, ith + 1, neighbor))
        
        res = float('inf')
        for i in distances[dst]:
            if i < res:
                res = i
        return res if res != float('inf') else -1

            






