# https://leetcode.com/problems/next-greater-node-in-linked-list/description/

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    #howtowork
    #revision
    #implogic
    def nextLargerNodes(self, head: ListNode | None) -> list[int]:
        arr = []
        curr = head
        while curr:
            arr.append(curr.val)
            curr = curr.next

        res = [0] * len(arr)
        stack = []
        for i,ele in enumerate(arr):
            while stack and arr[stack[-1]] < ele:
                j = stack.pop()
                res[j] = ele
            stack.append(i)

        # print(next_greater)
        return res

sol = Solution()
head = ListNode(2)
head.next = ListNode(7)
head.next.next = ListNode(4)
head.next.next.next = ListNode(3)
head.next.next.next.next = ListNode(5)
print(sol.nextLargerNodes(head))