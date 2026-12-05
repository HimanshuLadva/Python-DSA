# https://leetcode.com/problems/next-greater-element-ii/description/

class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        next_greater = []
        n = len(nums)
        for i in range(n):
            j = (i + 1) % n
            flag = False
            while i != j:
                if nums[j] > nums[i]:
                    next_greater.append(nums[j])
                    flag = True
                    break

                j = (j + 1) % n

            if not flag:
                next_greater.append(-1)

        # print(next_greater)
        return next_greater

sol = Solution()
sol.nextGreaterElements(nums = [1,2,3,4,3])        