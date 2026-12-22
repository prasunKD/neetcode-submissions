class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = []
        for i in s:
            t = ord(i)
            if 65 <= t <= 90:
                res.append(chr(t+32))
            elif 97 <= t <= 122 or 48 <= t <= 57:
                res.append(i)
        
        return res == res[::-1]






        