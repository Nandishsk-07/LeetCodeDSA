class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        group_id = m
        for i in xrange(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
        item_adj = [[] for _ in xrange(n)]
        item_indegree = [0] * n
        group_adj = [set() for _ in xrange(group_id)]
        group_indegree = [0] * group_id
        for curr in xrange(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1
                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_adj[prev_group]:
                    group_adj[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1
        def topo_sort(adj, indegree):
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
        items_in_group = [[] for _ in xrange(group_id)]
        for item in item_order:
            items_in_group[group[item]].append(item)
        ans = []
        for g in group_order:
            ans.extend(items_in_group[g])
        return ans
        