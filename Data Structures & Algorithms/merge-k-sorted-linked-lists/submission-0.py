import heapq
from typing import List, Optional

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        min_heap = []
        
        # 1. Push the head node of every non-empty list into the min-heap
        for i, node in enumerate(lists):
            if node is not None:
                heapq.heappush(min_heap, (node.val, i, node))
        
        # 2. Anchor the merged chain with a dummy head and a moving tail pointer
        dummy = ListNode(0)
        tail = dummy
        
        # 3. Pop the smallest available node, attach it, and push its successor
        while min_heap:
            val, i, curr = heapq.heappop(min_heap)
            tail.next = curr # assign the previous tail's pointer to the node we added (curr)
            tail = tail.next # tail is now the last node we added (curr)
            
            if curr.next is not None: # curr.next is the subsequent value for that list we just explored
                heapq.heappush(min_heap, (curr.next.val, i, curr.next)) # add to the min heap
            # if nothing, we dont push anything there and the minheap gets smaller
                
        return dummy.next