class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l,r = 0,len(matrix)-1

        while l <= r:
            mid = l + (r-l) // 2

            if target in matrix[mid]:
                return True
            elif target < matrix[mid][0]:
                r = mid - 1
            else:
                l = mid + 1
        
        return False


        