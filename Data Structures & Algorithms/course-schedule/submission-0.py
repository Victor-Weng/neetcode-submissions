from collections import defaultdict, deque
from typing import List

class Solution:
    # 
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # look for cycle. if cycle, can't finish
        # prerequisites[i] = [a,b] MUST TAKE B TO FINISH A
        adjArr = defaultdict(list)
        indegree = [0]*(numCourses)

        # build the adjancency array. A depends on B, so B comes before A
        # {"Depedency":dependent}
        for pair in prerequisites:
            a = pair[0]
            b = pair[1]
            adjArr[b].append(a)
            indegree[a] += 1 # a depends on another thing
        
        # starters (no dependencies) are the ones with 0 indegree
        queue = deque([i for i in range(numCourses) if indegree[i] == 0])
        topo_order = []
        
        while queue:
            curr = queue.popleft()
            topo_order.append(curr)

            # find what other nodes are dependent on bro, what arrays are DEPENDENT on this
            # one that we just added to the list, what OTHER NODES havae a directed edge coming from this CURR node
            for neighbor in adjArr[curr]:
                indegree[neighbor] -= 1 # LOWER THE INDEGREE
                if indegree[neighbor] == 0: # IF THE INDEGREE IS 0 NOW i.e. ALL dependencies satisfied
                    queue.append(neighbor)

        if len(topo_order) != numCourses:
            return False

        return True
        