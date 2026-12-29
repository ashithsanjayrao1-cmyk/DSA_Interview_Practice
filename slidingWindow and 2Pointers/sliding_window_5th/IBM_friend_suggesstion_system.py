from collections import defaultdict
import heapq

class Solution():

    def suggest_friends(friends,t):
        adj = defaultdict(set)
        for u, v in friends:
            if u == v:
                continue
            adj[u].add(v)
            adj[v].add(u)

        direct_friends = adj.get(t)
        if not direct_friends:
            return []   

        mutual_counts = defaultdict(int)
        for friend in direct_friends:
            for candidate in adj[friend]:
                if candidate != t and candidate not in direct_friends:
                    mutual_counts[candidate] += 1

        top_3 = heapq.nsmallest(
            3,
            mutual_counts.items(),
            key=lambda item: (-item[1], item[0])
        )
        return [user for user, _ in top_3]

s1 = Solution()
print(s1.suggest_friends(
    [
        ["Alice", "Bob"], ["Alice", "Carol"], ["Alice", "Dave"],
        ["Bob", "Carol"], ["Bob", "Eve"], ["Bob", "Frank"],
        ["Carol", "Dave"], ["Carol", "Grace"], ["Dave", "Grace"],
        ["Dave", "Henry"], ["Eve", "Frank"], ["Eve", "Grace"],
        ["Frank", "Grace"]
    ],"Alice"
    
))


