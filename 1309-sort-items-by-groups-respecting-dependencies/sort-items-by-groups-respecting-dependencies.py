class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
        item_adj = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_adj = [set() for _ in range(group_id)]
        group_indegree = [0] * group_id
        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1
                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_adj[prev_group]:
                    group_adj[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1
        def topo_sort(adj, indegree) -> list[int]:
            queue = deque(node for node, deg in enumerate(indegree) if deg == 0)
            order = []
            while queue:
                u = queue.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)
            return order if len(order) == len(indegree) else []
        item_order = topo_sort(item_adj, item_indegree)
        if not item_order:
            return []
        group_order = topo_sort(group_adj, group_indegree)
        if not group_order:
            return []
        items_in_group = [[] for _ in range(group_id)]
        for item in item_order:
            items_in_group[group[item]].append(item)
        ans = []
        for g in group_order:
            ans.extend(items_in_group[g])
        return ans
        