import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # kth largest element -> heap only keeps the top k elements.

        if len(nums) < k:
            return None

        heap = nums[:k]
        heapq.heapify(heap)

        for n in nums[k:]:
            #print(f"heap:{heap}\n")
            if n > heap[0]:
                heapq.heapreplace(heap,n)
            

        #print(heap)
        return heap[0]