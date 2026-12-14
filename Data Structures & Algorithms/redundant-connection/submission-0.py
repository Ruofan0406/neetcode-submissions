class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)

        parent = list(range(n+1))
        size = [1]*(n+1)

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(a, b):
            roota = find(a)
            rootb = find(b)

            if roota == rootb:
                return False

            if size[roota] < size[rootb]:
                roota, rootb = rootb, roota

            parent[rootb] = roota
            size[roota] += size[rootb]

            return True

        for a, b in edges:
            if not union(a, b):
                return [a, b]

        return []