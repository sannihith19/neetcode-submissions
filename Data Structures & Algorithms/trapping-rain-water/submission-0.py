class Solution:
    def trap(self, height: List[int]) -> int:
        leftMax = rightMax = 0
        l = 0
        r = len(height) - 1
        total = 0
        while l<=r:
            leftMax = max(leftMax, height[l])
            rightMax = max(rightMax, height[r])
            if height[l] <= height[r]:
                total += max(0, (min(leftMax, rightMax)-height[l]))
                l+=1
            else:
                total += max(0, (min(leftMax, rightMax)-height[r]))
                r-=1
        return total
        