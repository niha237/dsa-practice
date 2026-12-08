#we use two pointers one at start and one from end we skip the nonaplha
#time complexity is 0(n) as each character is checked once for n number of charecters in a string
class Solution(object):
    def isPalindrome(self, s):
        left = 0
        right = len(s) - 1

        while left < right:

            if not s[left].isalnum():
                left += 1
            elif not s[right].isalnum():
                right -= 1
            else:
                if s[left].lower() != s[right].lower():
                    return False

                left += 1
                right -= 1

        return True
    
    