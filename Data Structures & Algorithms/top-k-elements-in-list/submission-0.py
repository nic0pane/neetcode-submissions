class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for i in nums:
            frequency[i] = frequency.get(i, 0) + 1
        
        return sorted(frequency, key=frequency.get, reverse=True)[:k]