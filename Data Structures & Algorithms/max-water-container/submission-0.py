class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # O(n) solution ->
        res = 0
        l, r = 0, len(heights) - 1

        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            res = max(res, area)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return res

        # Brute force method O(n*2)
        # res = 0
        # for l in range(len(l)):
        #    for r in range(len(r)):
        #        area = (r - l) * min(heights[l], heights[r])
        #        res = max(res, area)
        # return res

        