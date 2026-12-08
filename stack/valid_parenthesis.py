class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        dict ={
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        for ch in s:
                if ch in dict.values():
                    stack.append(ch)
                if ch in dict:
                    if not stack or stack.pop() != dict[ch]:
                        return False

        return not stack

                


