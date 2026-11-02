import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # Need to notice that it says " there exists exactly one path between each pair of points, this is a tree data structure
        adjacency_map = {key: [] for key in range(len(points))}
        for i in range(len(points)):
            for j in range(i+1, len(points)):
                distance = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                adjacency_map[i].append((j, distance))
                adjacency_map[j].append((i, distance))


        visited = set()
        min_heap = [(0, 0)] #(cost, index), the heap is sorted by the size of the distance not the index we are at
        total_cost = 0

        while(len(visited) < len(points)):
            cost, index = heapq.heappop(min_heap)
            if index in visited:
                continue
            visited.add(index)
            total_cost += cost
            for neighbour, distance in adjacency_map[index]:
                if neighbour not in visited:
                    heapq.heappush(min_heap, (distance, neighbour))
        return total_cost