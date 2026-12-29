class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n,l,best = len(s), 0, 0
        prevMap = defaultdict(int)
        for r in range(n):
            prevMap[s[r]] += 1
            replacements = (r - l + 1) - max(prevMap.values())

            while replacements > k:
                # shrink l 
                l += 1

                # remove prev element in hashmap
                prevMap[s[l-1]] -= 1

                # update replacements?
                replacements -= 1
            

            
            best = max(best, r - l + 1)
        
        return best
        
            

        