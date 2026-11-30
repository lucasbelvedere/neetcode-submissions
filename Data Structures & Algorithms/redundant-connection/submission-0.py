'''
Input: A list edges that represent the edges of a graph, including n edges.
Output: the last edge in edges that can be removed to turn the graph in a connected, non-cyclical graph.

Approach: To run a topological sort algorithm in the graph created by the edges list. That way we add node by node to the queue that we are going to run BFS, in a way that we will eventually end up with one or more edges that haven't been visited. We can return the first one that is not within the list of visited and that should be the answer.

Plan:
def findRedundantConnection:
    declare and initalize a graph based on the list edges passed as a parameter
    declare and initialize a degree for the topological sort, and ensure that each node within it has the total number of degrees correctly
    declare and initialize visited
    initialize a queue with all nodes from degree equal to 1
    call bfs with this queue
    for every edge within edges but reversed:
        if neither nodes are in visited
            return edge
    return edges[-1]
def bfs(queue):
    while queue:
        temp = queue.popleft()
        for neighbor in self.graph:
            self.degree[neighbor] -= 1
            if self.degree[neighbor] == 1
                add to the queue and visited set
'''

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        self.graph = defaultdict(list)
        for edge in edges:
            self.graph[edge[1]].append(edge[0])
            self.graph[edge[0]].append(edge[1])

        self.degree = defaultdict(int)
        for node in self.graph:
            for neighbor in self.graph[node]:
                self.degree[neighbor] += 1
        
        self.visited = set()
        queue = deque([node for node, val in self.degree.items() if val == 1])
        self.bfs(queue)
        
        for edge in reversed(edges):
            if edge[1] not in self.visited and edge[0] not in self.visited:
                return edge
        return edges[-1]
    
    def bfs(self, queue):
        while queue:
            temp = queue.popleft()
            self.visited.add(temp)
            for neighbor in self.graph[temp]:
                self.degree[neighbor] -= 1
                if self.degree[neighbor] == 1:
                    queue.append(neighbor)
        