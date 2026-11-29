class Solution:
    def friendRequests(self, n, restrictions, requests):
        res = [False] * len(requests)
        enemies = [set() for i in range(n)]
        friends = list(range(n))
        for a, b in restrictions:
            enemies[a].add(b)
            enemies[b].add(a)
        def find_root(i):
            while friends[i] != i:i = friends[i]
            return i
        for i, (x, y) in enumerate(requests):
            person_a = find_root(x)
            person_b = find_root(y)
            a_enemies = enemies[person_a]
            b_enemies = enemies[person_b]
            if person_a == person_b:res[i] = True
            elif person_b not in a_enemies and person_a not in b_enemies:
                friends[person_b] = person_a
                a_enemies |= b_enemies
                for k in b_enemies:
                    enemies[k].add(person_a)
                res[i] = True
            else:res[i] = False
        return res