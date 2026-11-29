class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))
        rank = [0] * n
        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(a: int, b: int) -> None:
            if rank[a] < rank[b]:
                parent[a] = b
            elif rank[a] > rank[b]:
                parent[b] = a
            else:
                parent[b] = a
                rank[a] += 1
        result = []
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)
            if root_u == root_v:
                result.append(True)
                continue
            can_connect = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_connect = False
                    break
            if can_connect:
                union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)
        return result