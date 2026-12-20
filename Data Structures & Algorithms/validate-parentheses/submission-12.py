class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {')':'(',']':'[','}':'{'}
        stack = []
        for e in s:
            if e in closeToOpen:
                if stack and stack[-1] == closeToOpen[e]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(e)
        return not stack

        