class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # find pivot

        l,r = 0,len(nums)-1

        while l < r:
            mid = (l+r)//2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        
        pivot = l


        # pick search array
        condition_1 = nums[pivot] <= target <= nums[len(nums)-1]
        condition_2 = nums[0] <= target <= nums[pivot-1]

        if condition_1:
            l,r = pivot,len(nums)-1
            while l <= r:
                mid = (l+r)//2

                if nums[mid] == target:
                    return mid
                elif target > nums[mid]:
                    l = mid+1
                else:
                    r = mid-1
            
        elif condition_2:
            l,r = 0,pivot-1
            while l <= r:
                mid = (l+r)//2

                if nums[mid] == target:
                    return mid
                elif target > nums[mid]:
                    l = mid+1
                else:
                    r = mid-1
        
        return -1

        