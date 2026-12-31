class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left,right = 0,len(matrix)-1
        mid = 0

        while left <= right:
            mid = left + (right - left) // 2

            if target >= matrix[mid][0] and target <= matrix[mid][-1]:
                break
            elif target > matrix[mid][-1]:
                left = mid + 1
            elif target < matrix[mid][0]:
                right = mid - 1
        
        nums = matrix[mid]
        left,right = 0,len(nums)-1

        while left <= right:
            mid = left + (right - left) // 2

            if target == nums[mid]:
                return True
            elif target > nums[mid]:
                left = mid + 1
            else:
                right = mid - 1
        
        return False

        

                
            

        