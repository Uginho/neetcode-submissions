class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closed_hash = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for i in s:
            if i in "([{":
                stack.append(i)
            elif i in closed_hash:
                if stack and stack[-1] == closed_hash[i]:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0
