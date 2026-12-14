class Solution:
    def countPyramids(self, grid):
        def count(G):
            ans = 0 
            prv = [0] * len(G[0])
            for row in G:
                cur = row[:]
                for c in range(1, len(row) - 1):
                    if row[c]:
                        above = min(prv[c - 1], prv[c], prv[c + 1])
                        cur[c] += above
                        ans += above
                prv = cur
            return ans
        return count(grid) + count(grid[::-1])