import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        newS = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
        front, end = 0, len(newS)-1

        while (front<end):
            if newS[front] != newS[end]:
                return False
            else:
                front += 1
                end -= 1
        return True
        