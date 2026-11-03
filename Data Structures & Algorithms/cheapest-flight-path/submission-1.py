import heapq
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        '''
        We have a weighted graph.

        We will need to create an adjacency list

        {
            from_i = [to_i, price]
        
        }
        '''
        adjacency_list = {key: [] for key in range(n)}
        for key, value, cost in flights:
            adjacency_list[key].append((value, cost))

        cheapest_price = float('inf')
        min_heap = [(0, src, 0)] #(cost, source, stops)
        visited = set()

        while min_heap:
            cost, airport, stops = heapq.heappop(min_heap)
            
            if airport == dst:
                cheapest_price = min(cheapest_price, cost)
                continue

            if stops > k or (airport, stops) in visited:
                continue

            visited.add((airport, stops))

            for neighbour, price in adjacency_list[airport]:
                heapq.heappush(min_heap, (cost + price, neighbour, stops + 1))

        if cheapest_price == float('inf'):
            return -1
        else:
            return int(cheapest_price)