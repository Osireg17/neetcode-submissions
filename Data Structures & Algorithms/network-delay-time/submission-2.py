import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjacency_map = {key: [] for key in range(1, n+1)} # n wasn't 0 indexed
        for source, target, time in times:
            adjacency_map[source].append([target, time])

        print(adjacency_map)
        visited = set()
        min_heap = [(0, k)]
        total_time = 0

        while min_heap:
            time, node = heapq.heappop(min_heap)
            if node in visited:
                continue
            visited.add(node)
            total_time = max(total_time, time) # we aren't keeping track of single time but the total time it took to get to the current index
            for neighbor, travel_time in adjacency_map[node]:
                if neighbor not in visited:
                    heapq.heappush(min_heap, (travel_time + time, neighbor))

        return total_time if len(visited) == n else -1