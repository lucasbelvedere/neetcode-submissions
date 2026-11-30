'''
Input: two strings, beginWord and endWord, as well as wordList, a list of possible words
Output: the minimum number of words in the transformation sequence from beginWord to endWord, or 0 if there's no possible sequence

Approach: instead of building a graph by comparing every word with every other word (too slow), we build a dictionary where each key is a pattern and the value is a list of all the words that match that pattern. For example:
                cat
    1. *at      2. c*t      3. ca*

                hat
    1. *at      2. h*t      3. ha*

So the dictionary would look like:
    "*at": ["cat", "hat"]
    "c*t": ["cat"]
    "ca*": ["cat"]
    "h*t": ["hat"]
    "ha*": ["hat"]

As we can see, cat and hat are neighbors since they share the pattern *at. So to find all the neighbors of a word, we just create its patterns and look up every word in their lists. That way, the dictionary works as our graph, and we never have to compare pairs of words.

Once we build the dictionary, we run BFS one level at a time, where the queue is initialized with beginWord. Each level is one more word in the sequence, so we either return the count once we pop endWord, or 0 if endWord is never found.

Edge cases: if endWord is not in wordList, return 0 right away, since there's no way to reach it.

Plan:
def ladderLength():
    - if endWord not in wordList:
        - return 0
    - declare and initialize patterns = defaultdict(list)
    - for word in wordList:
        - for pattern in createPatterns(word):
            - add word to patterns[pattern]

    - declare and initialize a queue with beginWord as its only node
    - declare and initialize visited with beginWord in it
    - return what bfs(queue, visited, endWord, patterns) returns

def bfs(queue, visited, endWord, patterns):
    - count = 0
    - while queue:
        - count += 1
        - for _ in range(len(queue)):
            - temp = queue.popleft()
            - if temp == endWord:
                - return count
            - for pattern in createPatterns(temp):
                - for neighbor in patterns[pattern]:
                    - if neighbor not in visited:
                        - add neighbor to visited and to the queue
    - return 0

def createPatterns(word):
    - patterns = []
    - for i in range(len(word)):
        - create a new pattern by replacing word[i] with "*"
        - add it to patterns
    - return patterns

Time complexity: O(N * L^2), where N is the number of words in wordList and L is the length of each word. Each word has L patterns, and building each pattern takes O(L), both when we build the dictionary and when each word gets popped during the BFS
Space complexity: O(N * L^2) for the patterns dictionary, since each of the N words is stored under L patterns, and each pattern key has length L
'''

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        patterns = defaultdict(list)

        for word in wordList:
            for pattern in self.createPatterns(word):
                patterns[pattern].append(word)

        queue = deque([beginWord])
        visited = set([beginWord])
        return self.bfs(queue, visited, endWord, patterns)

    def bfs(self, queue, visited, endWord, patterns):
        count = 0

        while queue:
            count += 1
            for _ in range(len(queue)):
                temp = queue.popleft()
                if temp == endWord:
                    return count
                for pattern in self.createPatterns(temp):
                    for neighbor in patterns[pattern]:
                        if neighbor not in visited:
                            visited.add(neighbor)
                            queue.append(neighbor)

        return 0

    def createPatterns(self, word):
        patterns = []
        for i in range(len(word)):
            ptr = word[:i] + '*' + word[i+1:]
            patterns.append(ptr)

        return patterns
        