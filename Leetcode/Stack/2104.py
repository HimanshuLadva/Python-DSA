# https://leetcode.com/problems/sum-of-subarray-ranges/
class Solution:
    #howtowork
    #revision
    #implogic
    def subArrayRanges(self, nums: list[int]) -> int:
        def biggest_sum(arr):
            n = len(arr)
            left = [0] * n
            right = [0] * n

            stack = []
            for i in range(n):
                while stack and arr[stack[-1]] <= arr[i]:
                    stack.pop()
                wall = stack[-1] if stack else -1
                left[i] = i - wall
                stack.append(i)

            print(f"left = {left}, arr = {arr}")

            stack = []
            for i in range(n-1, -1, -1):
                while stack and arr[stack[-1]] < arr[i]:
                    stack.pop()
                wall = stack[-1] if stack else n
                right[i] = wall - i
                stack.append(i)

            print(f"right = {right}, arr = {arr}")
            total = 0
            for i in range(n):
                total += arr[i] * left[i] * right[i]

            return total

        negated = [-x for x in nums]     
        return biggest_sum(nums) + biggest_sum(negated) 
    
    #TLE
    def subArrayRanges1(self, nums: list[int]) -> int:
        n = len(nums)

        res = 0
        for i in range(n):
            for j in range(i+1, n+1):
                arr = nums[i:j]
                res += (max(arr) - min(arr))

        # print(res)
        return res

sol = Solution()
print(sol.subArrayRanges(nums = [1,2,3]))