class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        pairs = [[x,y] for x,y in zip(position,speed)]
        stack = []

        for p,s in sorted(pairs)[::-1]:
            time = (target-p)/s
            if stack and stack[-1] >= time:
                continue
            stack.append(time)
        
        return len(stack)
            



        