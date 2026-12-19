class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort() #[2,20,4,10,3,4,5] -> [2,3,4,4,5,10,20]
        # skip duplicates prev == curr
        # re-count subsequence when prev != curr-1 ->
        # re-assign longest with max(prev-longest,curr length)

        n = len(nums)
        if not nums:
            return 0

        longest = 1
        counter = 1

        print(nums)

        for i in range(1,n):

            curr = nums[i]
            prev = nums[i-1]
            if prev == curr:
                continue
            elif prev != curr-1:
                longest = max(counter,longest)
                counter = 1
            else:
                counter+=1
            
        
            

        return max(longest,counter)
        

            
            
        