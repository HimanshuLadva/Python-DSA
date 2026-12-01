# https://leetcode.com/problems/next-greater-element-i/description/

#howtowork
#revision
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        next_grater = {}

        for num in nums2:
            while stack and num > stack[-1]:
                next_grater[stack.pop()] = num
            stack.append(num)

        result = []
        for num in nums1:
            result.append(next_grater.get(num, -1))

        return result
    
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        next_grater = {}

        for num in nums2:
            while stack and num > stack[-1]:
                next_grater[stack.pop()] = num

            stack.append(num)

        for x in stack:
            next_grater[x] = -1

        return [next_grater[x] for x in nums1]

sol = Solution()
sol.nextGreaterElement(nums1 = [4,1,2], nums2 = [1,3,4,2])        