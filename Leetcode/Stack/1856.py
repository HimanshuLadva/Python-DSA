# https://leetcode.com/problems/maximum-subarray-min-product/description/

class Solution:
    #howtowork
    #revision
    #implogic
    def maxSumMinProduct(self, nums: list[int]) -> int:
        MOD = 10 ** 9 + 7
        n = len(nums)
        prefix = [0] * (n+1)
        for i in range(n):
            prefix[i+1] = prefix[i] + nums[i]

        # print(prefix)
        stack = []
        ans = 0

        for i in range(n+1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                j = stack.pop()
                left = stack[-1] if stack else -1

                total = prefix[i] - prefix[left + 1]
                ans = max(ans, total * nums[j])

            stack.append(i)

        return ans % MOD

    #TLE
    def maxSumMinProductV1(self, nums: list[int]) -> int:
        MOD = 10 ** 9 + 7
        ans = 0
        n = len(nums)
        for i in range(n):
            for j in range(i+1, n+1):
                arr = nums[i:j]
                ans = max(ans, (min(arr) * sum(arr)) % MOD)
                # print(nums[i:j], min(nums[i:j]), min(nums[i:j]) * sum(nums[i:j]))
        return ans

sol = Solution()
print(sol.maxSumMinProduct(nums = [2,3,3,1,2]))