class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for ch in s:
            if ch == '[':
                stack.append(']')
            elif ch == '{':
                stack.append('}')
            elif ch == '(':
                stack.append(')')
            else:
                if stack and stack[-1] == ch:
                    stack.pop()
                else:
                    return False
        
        if not stack:
            return True
        else:
            return False