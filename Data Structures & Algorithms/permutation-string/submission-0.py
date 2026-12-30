class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n,m,l = len(s2),len(s1),0
        windowMap = dict(Counter(s1))
        prevMap = defaultdict(int)
        for r in range(n):                
            prevMap[s2[r]] += 1
            while (r - l + 1) > m:
                prevMap[s2[l]] -= 1
                
                if prevMap[s2[l]] == 0:
                    del prevMap[s2[l]] 

                l += 1
            if prevMap == windowMap:
                return prevMap == windowMap
            print(dict(prevMap))
            print(windowMap)
            print(windowMap==dict(prevMap))
            print("")
        return False
        
            
        
        







        