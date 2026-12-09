class UnionFind:
    def __init__(self, n: int):
        # Initially, each element is its own parent (n disjoint sets)
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n  # Tracks the number of disjoint components

    def find(self, x: int) -> int:
        # Path compression: point nodes directly to the root
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        root_x = self.find(x)
        root_y = self.find(y)

        # Already in the same set
        if root_x == root_y:
            return False

        # Union by rank: attach the shorter tree under the taller tree
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        self.count -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))

        emailsToAccount = {}

        for i, a in enumerate(accounts):
            for e in a[1:]:
                if e in emailsToAccount:
                    uf.union(i, emailsToAccount[e])
                else:
                    emailsToAccount[e] = i
        
        emailGroup = defaultdict(list)
        
        for e, i in emailsToAccount.items():
            leader = uf.find(i)
            emailGroup[leader].append(e)

        res = []

        for i, e in emailGroup.items():
            name = accounts[i][0]
            res.append([name] + sorted(emailGroup[i]))

        return res
        