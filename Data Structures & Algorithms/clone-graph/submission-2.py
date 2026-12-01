"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        dic={}
        def dfs(curr):
            if curr and curr not in dic:
                dic[curr]=Node(curr.val)
                for neighbor in curr.neighbors:
                    dfs(neighbor)
        dfs(node)
        for temp in dic:
            curr=dic[temp]
            for neighbors in temp.neighbors:
                curr.neighbors.append(dic[neighbors])
        return dic[node]