class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)

        heap = [-cnt for cnt in count.values()]
        heapq.heapify(heap)

        q = deque()
        time = 0

        while heap or q:
            time += 1

            if not heap and q:
                time = max(time, q[0][1])

            if q and q[0][1] <= time:
                cnt, ready_time = q.popleft()
                heapq.heappush(heap, cnt)

            if heap:
                cnt = heapq.heappop(heap) + 1

                if cnt != 0:
                    q.append((cnt, time + n + 1))

        return time