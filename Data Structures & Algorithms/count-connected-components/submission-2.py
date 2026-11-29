'''
Input: an integer n that represents the total number of nodes in a graph (labeled 0 to n - 1), and a list of undirected edges, where each edge [ai, bi] connects ai and bi
Output: the number of connected components in the graph

Approach: a for loop that goes through every node from 0 to n - 1, using a visited set to check if the node has already been traversed. If it hasn't been, we increment the number of connected components and run BFS from that node, which marks its whole component as visited.

PLAN:
def countComponents:
    - declare and initialize a set visited
    - declare and initialize a dict graph, defaultdict(list)
    - for every edge [ai, bi]:
        - add bi to ai's list and ai to bi's list in graph, since it's undirected

    - count = 0
    - for every node from 0 to n - 1 (not just the nodes in graph, so nodes with no edges also get counted):
        - if it's not in visited:
            - count += 1
            - visited.add(node)
            - call bfs(deque([node]))

    - return count

def bfs(queue):
    - while queue:
        - temp = queue.popleft()
        - for every neighbor of temp:
            - if neighbor not in visited:
                - add it to the queue and visited

Time complexity: O(V + E), where V is n and E is the number of edges
Space complexity: O(V + E) for the graph, the visited set, and the queue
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
        