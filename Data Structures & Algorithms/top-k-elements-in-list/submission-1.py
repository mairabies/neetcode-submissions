class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Hash map where key is count and value is array of that count
        count = {}
        frequency = [ [] for _ in range(len(nums) + 1) ]    # 2d array where index is freq, and value is an array with nums that have that freq
        
        for num in nums:
            count[num] = count.get(num, 0) + 1
            # The num finds the appropriate bucket index automatically
            # .get() gets the value related to key (num), and if no value default to 0
            
        for num, c in count.items():        # go through every key value pair
            frequency[c].append(num)        # num occurs c number of times
                                            # Basically turning the hashmap into an array for the auto sort
        
        topK = []
        for i in range(len(frequency) - 1, 0, -1):
            for num in frequency[i]:
                topK.append(num)                
                if len(topK) == k:
                    return topK

        return topK

