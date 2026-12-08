"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, source: 'Optional[Node]') -> 'Optional[Node]':
        currentResult = result = Node(0)
        currentSource = source
        cache = dict()
        while currentSource:
            currentResult.next = Node(currentSource.val)
            cache[currentSource] = currentResult.next
            currentSource, currentResult = currentSource.next, currentResult.next
        currentSource, currentResult = source, result.next
        while currentResult and currentResult:
            currentResult.random = cache.get(currentSource.random, None)
            currentSource, currentResult = currentSource.next, currentResult.next
        return result.next