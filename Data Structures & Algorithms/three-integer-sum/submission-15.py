class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)

        lo, hi = 0, n - 1
        res = []

        for i in range(n - 2):
            if i != 0:
                if nums[i - 1] == nums[i]:
                    continue
            lo = i + 1
            hi = n - 1
            while lo < hi:
                if nums[lo] + nums[hi] + nums[i] == 0:
                    res.append([nums[lo], nums[hi], nums[i]])
                    

                    lo += 1
                    hi -= 1

                    while lo < hi and nums[lo-1] == nums[lo]:
                        lo+=1
                    while lo < hi and nums[hi+1] == nums[hi]:
                        hi-=1
                        
                elif nums[lo] + nums[hi] + nums[i] < 0:
                    
                    lo += 1
                elif nums[lo] + nums[hi] + nums[i] > 0:
                    
                    hi -= 1

        return res
