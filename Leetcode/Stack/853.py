# https://leetcode.com/problems/car-fleet/

class Solution:
    #revision
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = sorted(zip(position,speed), reverse=True)
        stack = []
        for p,s in cars:
            time = (target - p) / s

            # if there is not group ahead, a car starts its own group
            # if car cannot catch group ahead, it travels alone; otherwise it joins the group
            # if car speed is higher it can join group, but if car speed slow so it cannot join group
            if not stack or time > stack[-1]:
                stack.append(time)
            
            print(time)
        print(stack)
        return len(stack)
    
    def carFleetV1(self, target: int, position: list[int], speed: list[int]) -> int:
        n = len(position)

        count = 0
        for i in range(n):
            res = (target - position[i]) / speed[i]
            if res.is_integer():
                count += 1
                print(res)
        return count

sol = Solution()
sol.carFleet(target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3])