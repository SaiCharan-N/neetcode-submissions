class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        dic = {i: float('inf') for i in range(1, n + 1)}

        adj = {i: [] for i in range(1, n + 1)}

        for u, v, w in times:
            adj[u].append([v, w])

        dic[k] = 0

        queue = []
        heapq.heappush(queue, (0, k))

        while queue:
            dist, node = heapq.heappop(queue)

            if dist > dic[node]:
                continue

            for nei, time in adj[node]:

                if dist + time < dic[nei]:
                    dic[nei] = dist + time
                    heapq.heappush(queue, (dist + time, nei))

        if float('inf') in dic.values():
            return -1

        return max(dic.values())