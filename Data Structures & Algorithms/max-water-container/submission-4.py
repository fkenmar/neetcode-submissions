class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left,right = 0,n-1
        area = 0
        while left < right:
            height = min(heights[left],heights[right])
            length = right - left
            area = max(area,height*length)
            if heights[left] > heights[right]:
                right-=1
            else:
                left+=1

        return area

        