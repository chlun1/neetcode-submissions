class Solution:
    def minSwaps(self, s: str) -> int:
        stack = []
        for c in s:
            if c == "]":
                if stack and stack[-1] == "[":
                    stack.pop()
                else:
                    stack.append(c)
            else:
                stack.append(c)

        res = 0

        while stack:
            l = 0
            while stack[l] == "[":
                l += 1
                
            r = len(stack) - 1
            while stack[r] == "]":
                r -= 1

            stack[l], stack[r] = stack[r], stack[l]

            new_stack = []

            for c in stack:
                if c == "]":
                    if new_stack and new_stack[-1] == "[":
                        new_stack.pop()
                    else:
                        new_stack.append(c)
                else:
                    new_stack.append(c)

            stack = new_stack
            res += 1

        return res
        