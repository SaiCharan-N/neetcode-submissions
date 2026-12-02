from collections import deque
from typing import List

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        # Build graph: prerequisite -> course
        for course, prerequisite in prerequisites:
            adj[prerequisite].append(course)
            indegree[course] += 1

        # Add courses with no prerequisites
        queue = deque()

        for course in range(numCourses):
            if indegree[course] == 0:
                queue.append(course)

        order = []

        # Topological sorting using BFS
        while queue:
            course = queue.popleft()
            order.append(course)

            for neighbor in adj[course]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # If a cycle exists, not all courses can be completed
        if len(order) != numCourses:
            return []

        return order