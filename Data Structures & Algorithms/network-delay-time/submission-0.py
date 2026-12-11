class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minH = []
        adj = collections.defaultdict(list)

        for u, v, w in times:
            adj[u].append((v, w))

        # minH based on 
        heapq.heappush(minH, (0, k))

        visit = set()
        res = 0

        while minH:
            
            cost, node = heapq.heappop(minH)
            if node in visit:
                continue
            visit.add(node)

            res = max(res, cost)

            for nei, w in adj[node]:
                if nei in visit:
                    continue
                heapq.heappush(minH, (w + cost, nei))

        if len(visit) == n:
            return res
        else:
            return -1

