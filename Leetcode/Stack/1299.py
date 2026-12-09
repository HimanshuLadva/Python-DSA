# https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/

class Solution:
    #revision
    def replaceElements(self, arr: list[int]) -> list[int]:
        n = len(arr)
        max_ele = -1
        for i in range(n-1, -1, -1):
            curr = arr[i]
            arr[i] = max_ele
            max_ele = max(curr, max_ele)

        return arr
    #TLE
    def replaceElements1(self, arr: list[int]) -> list[int]:
        n = len(arr)
        ans = []

        for i in range(n-1):
            ans.append(max(arr[i+1:n]))
        ans.append(-1)

        return ans

sol = Solution()
print(sol.replaceElements(arr = [17,18,5,4,6,1]))