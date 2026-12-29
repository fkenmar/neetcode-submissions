class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n,l,best,maxFreq = len(s), 0, 0,0
        prevMap = defaultdict(int)
        for r in range(n):
            prevMap[s[r]] += 1
            maxFreq = max(maxFreq,prevMap[s[r]])

            if (r-l+1) - maxFreq  > k:
                

                # remove element in hashmap
                prevMap[s[l]] -= 1

                # shrink l 
                l += 1

              
            

            
            best = max(best, r - l + 1)
        
        return best
        
            

        