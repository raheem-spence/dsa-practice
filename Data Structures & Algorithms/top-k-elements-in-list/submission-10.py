class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # given: an integer array nums, an integer k
        # goal: return the k most frequent elements
        # approach: bucket sort where each bucket index corresponds to the frequency of that number so bucket at index 0, 0 count, bucket at index 1, 1 count, etc.
        # time: O(n)
        # space: O(n)

        # create buckets
        buckets = [[] for i in range(len(nums) + 1)]

        # fill buckets: store each number in a hashmap mapping number to frequency
        nums_map = {}
        for num in nums:
            count = nums_map.get(num, 0) + 1
            nums_map[num] = count
        
        for num, count in nums_map.items():
            buckets[count].append(num)
        
        # iterate backwards over the buckets returning the top k elements
        res = []
    
        for bucket in range(len(buckets) -1, 0, -1):
            for num in buckets[bucket]:
                res.append(num)
                if len(res) == k:
                    return res
               
        
        
