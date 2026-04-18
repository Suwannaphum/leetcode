class Solution:
    def isPalindrome(self, x: int) -> bool:
        result = str(x)
        if result == result[::-1]:
            return True
        else:
            return False