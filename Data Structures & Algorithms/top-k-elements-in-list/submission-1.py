class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myMap = {}
        minHeap = []
        toReturn = []
        for i in range (len(nums)):
            if (nums[i] not in myMap):
                myMap[nums[i]] = 1
            else: 
                myMap[nums[i]] += 1
            
        for key, val in myMap.items():
            heapq.heappush(minHeap,(val, key))
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        for i in range(k):
            key = minHeap.pop()      
            toReturn.append(key[1])
            
        
        return toReturn