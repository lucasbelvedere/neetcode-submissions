'''
Input: integer n that represents the total number of nodes in a graph, as well as edges.
Output: The number of connected components in the graph

Approach: A for loop to traverse every node in the graph, while using a visited set to see if the node has already been traversed. If not traversed, then run BFS in the node while incrementing the number of connected components.

PLAN:
def countComponents
    declare and initialize a set visited
    declare and initialize a dict graph, defaultdict(list)
    for every edge:
        add ai and bi to the graph, in addition to adding each other to their respective lists within graph

    count = 0
    for every node in graph:
        if not in visited:
            count += 1
            visited.add(node)
            call bfs(queue([node]))

    return count
def bfs(queue):
    while queue:
        temp = queue.popleft()
        for neighbor in neighbors from temp:
            if neighbor not in visited:
                add to queue and visited

Time complexity: O(V + E)
Space complexity: O(V + E)
'''

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        self.visited = set()
        self.graph = defaultdict(list)
        count = 0
        
        # adds every node to graphs, as well as its neighbors
        for edge in edges:
            self.graph[edge[0]].append(edge[1])
            self.graph[edge[1]].append(edge[0])

        for node in range(n):
            if node not in self.visited:
                count += 1
                self.visited.add(node)
                self.bfs(deque([node]))
                
        return count

    def bfs(self, queue):
        while queue:
            temp = queue.popleft()
            for neighbor in self.graph[temp]:
                if neighbor not in self.visited:
                    self.visited.add(neighbor)
                    queue.append(neighbor)
        