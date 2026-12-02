class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []

        c2pre = {}
        for c in range(numCourses):
            c2pre[c] =set()
        for c, pre in prerequisites:
            c2pre[c].add(pre)

        proven = set() # proven is visited set()
        def dfs(c, path):
            # dfs means if we can successfully take course c
            # base case
            if c in proven:
                return True
            if c in path:
                return False # cycle
                
            # main logic
            path.add(c)
            for pre in c2pre[c]:
                if not dfs(pre, path):
                    return False
            path.remove(c) 
            res.append(c) # postorder /topological sort
            proven.add(c) #memoization 
            return True
            
        for c in range(numCourses):
            if not dfs(c,set()):
                return []
        return res
        
#           Graph traversal	                                                Backtracking
# Goal	Visit/check each node once                               Explore every path/combination
# Examples	Islands, Course Schedule, clone graph	             Permutations, Word Search, all paths from source to target
# Tracking	visited, permanent: never remove	                path, temporary: add on enter, remove on undo
# Why	Reaching a node a second way gives no new information	Reaching a node a second way is a new answer, so you must allow it

# Topological sort / cycle detection by DFS uses both:

# path (temporary) detects a cycle on the current chain
# visited/proven (permanent) skips nodes already confirmed

# Your Course Schedule I code has both too: path and the course2pre[course] = [] trick.

# Rule of thumb:

# Traversal → always use a permanent visited.
# Backtracking → use path with undo, and usually no permanent visited, since that would block valid alternative paths.
# Cycle detection in a directed graph → both.
			