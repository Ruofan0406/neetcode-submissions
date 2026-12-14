class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)

        for u, v, t in times:
            adj[u].append((v, t))

        minHeap = [(0, k)]
        visited = set()
        time = 0

        while minHeap:
            distance, node = heapq.heappop(minHeap)

            if node in visited:
                continue

            visited.add(node)
            time = distance

            for neighbor, weight in adj[node]:
                if neighbor not in visited:
                    heapq.heappush(
                        minHeap,
                        (distance + weight, neighbor)
                    )

        return time if len(visited) == n else -1