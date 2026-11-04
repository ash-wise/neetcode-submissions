class Solution:
    def maxArea(self, heights: List[int]) -> int:
        basket = 0 

        left, right = 0, len(heights) - 1
    

        while left < right:
            hmin = min(heights[left], heights[right])
            width = right - left
            area = hmin*width

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1


            if area >= basket:
                basket = area
        return basket