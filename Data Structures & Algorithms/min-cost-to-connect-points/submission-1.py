class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        minHeap = [(0, 0)]
        visited = set()
        res = 0

        while len(visited) < n:
            cost, node = heapq.heappop(minHeap)

            if node in visited:
                continue

            visited.add(node)
            res += cost

            x1, y1 = points[node]

            for neighbor in range(n):
                if neighbor not in visited:
                    x2, y2 = points[neighbor]

                    weight = abs(x1 - x2) + abs(y1 - y2)

                    heapq.heappush(minHeap, (weight, neighbor))

        return res