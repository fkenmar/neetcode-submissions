class Solution:
    def isPalindrome(self, s: str) -> bool:

        s.lower()
        s = "".join(c.lower() for c in s if c.isalnum())
        n = len(s)

        if n == 1:
            return True

        left = 0
        right = n-1

        print(s)
        while left < right:
            if s[left] == s[right]:
                left +=1
                right -=1
            else:
                print(s[left])
                print(s[right])
                return False
        return True