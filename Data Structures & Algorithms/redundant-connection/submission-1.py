'''
Input: a list edges that represents the edges of an undirected graph with n nodes and n edges (a tree plus one extra edge)
Output: the edge that appears last in edges that can be removed to turn the graph into a connected graph with no cycles (a tree)

Approach: run a topological sort (Kahn's algorithm) on the graph built from the edges list, but using degree instead of indegree, since the graph is undirected. We start the queue with all the leaves (nodes with degree 1) and run BFS, trimming them one by one. Every time we trim a node, its neighbors lose an edge, and any neighbor that drops to degree 1 becomes a new leaf and goes into the queue. Nodes in the cycle always keep at least 2 edges, so they never get trimmed. Once the BFS is done, every node that wasn't visited is part of the cycle, so we go through edges backwards and return the first edge where neither node was visited.

Plan:
def findRedundantConnection:
    - declare and initialize a graph based on the list edges passed as a parameter (add both directions, since it's undirected)
    - declare and initialize degree, making sure each node has its correct number of edges
    - declare and initialize visited
    - initialize a queue with all the nodes whose degree equals 1
    - call bfs with this queue
    - for every edge in edges, in reverse:
        - if neither node is in visited:
            - return edge
    - return edges[-1]

def bfs(queue):
    - while queue:
        - temp = queue.popleft()
        - add temp to visited
        - for neighbor in self.graph[temp]:
            - self.degree[neighbor] -= 1
            - if self.degree[neighbor] == 1:
                - add neighbor to the queue

Time complexity: O(V + E), where V is the number of nodes and E is the number of edges, since building the graph and degree, running the BFS, and going through edges backwards each visit every node and edge at most once
Space complexity: O(V + E) for the graph, degree, visited, and the queue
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
        