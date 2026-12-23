class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for num in tokens:
            if num == '+':
                secondNum = stack.pop()
                firstNum = stack.pop()

                stack.append(firstNum + secondNum)
            elif num == '-':
                secondNum = stack.pop()
                firstNum = stack.pop()

                stack.append(firstNum - secondNum)
            elif num == '*':
                secondNum = stack.pop()
                firstNum = stack.pop()

                stack.append(firstNum * secondNum)
            elif num == '/':
                secondNum = stack.pop()
                firstNum = stack.pop()

                stack.append(int(firstNum / secondNum))
            else:
                stack.append(int(num))

        return stack[0]
        