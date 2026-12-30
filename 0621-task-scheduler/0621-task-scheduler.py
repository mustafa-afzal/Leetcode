class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        count = Counter(tasks)
        heap = [-cnt for cnt in count.values()]
        heapq.heapify(heap)
        q = deque()
        time = 0
        while q or heap:
            time += 1
            if heap:
                cnt = heapq.heappop(heap) + 1
                if cnt:
                    q.append([cnt, time + n])
            if q and q[0][1] == time:
                cnt = heapq.heappush(heap, q.popleft()[0])
        return time