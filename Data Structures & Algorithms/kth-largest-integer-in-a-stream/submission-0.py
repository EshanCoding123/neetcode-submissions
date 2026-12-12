import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.numbers=nums
        heapq.heapify(nums)
        self.kvalue=k
    def add(self, val: int) -> int:
        heapq.heappush(self.numbers,val)
        arr=heapq.nlargest(self.kvalue,self.numbers)
        return arr[self.kvalue-1]
