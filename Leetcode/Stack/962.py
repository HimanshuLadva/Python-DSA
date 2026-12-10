# https://leetcode.com/problems/maximum-width-ramp/description/

class Solution:
    #revision
    def maxWidthRamp(self, nums: list[int]) -> int:
        print(nums)
        n = len(nums)
        ans = 0
        stack = []

        for i in range(n):
            if not stack or nums[stack[-1]] > nums[i]:
                stack.append(i)

        # print(stack)
        for i in range(n-1, -1, -1):
            while stack and nums[stack[-1]] <= nums[i]:
                j = stack.pop()
                ans = max(ans, i - j)

        return ans
    
    def maxWidthRamp1(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            for j in range(i+1, n):
                if i < j and nums[i] <= nums[j]:
                    ans = max(ans, j - i)

        print(ans)
        return ans

sol = Solution()
print(sol.maxWidthRamp(nums = [9,8,1,0,1,9,4,0,4,1]))
print(sol.maxWidthRamp(nums = [6,0,8,2,1,5]))