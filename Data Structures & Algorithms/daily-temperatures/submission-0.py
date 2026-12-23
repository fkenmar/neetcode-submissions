class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        res = [0] * n

        for i,num in enumerate(temperatures):
            while stack and stack[-1][0] < num:
                stack_num,stack_i = stack.pop()
                res[stack_i] = i - stack_i

            stack.append((num,i))
        return res

        
        