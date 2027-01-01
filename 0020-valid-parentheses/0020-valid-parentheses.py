class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mp = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        for ch in s :
            if ch == '(' or ch == '[' or ch == '{':
                stack.append(ch)

            else:
                if not stack:
                    return False 
                elif stack[-1] == mp[ch]:
                    stack.pop()
                else :
                    return False
        
        return not stack 