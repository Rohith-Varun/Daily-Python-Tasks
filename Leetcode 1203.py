from collections import deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        group_adj: list[list[int]] = [[] for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                prev_group = group[prev]
                if prev_group != curr_group:
                    group_adj[prev_group].append(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(adj: list[list[int]], indegree: list[int], count: int) -> list[int]:
            queue = deque(node for node in range(count) if indegree[node] == 0)
            order: list[int] = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == count else []

        group_order = topo_sort(group_adj, group_indegree, total_groups)
        if not group_order:
            return []

        item_order = topo_sort(item_adj, item_indegree, n)
        if not item_order:
            return []

        grouped_items: list[list[int]] = [[] for _ in range(total_groups)]
        for item in item_order:
            grouped_items[group[item]].append(item)

        result: list[int] = []
        for g in group_order:
            result.extend(grouped_items[g])

        return result
