class Assisnment:
    def longestValidParentheses(self, s):
        stack = [-1]
        length = 0

        for i in range(len(s)):
            if s[i] == '(':
                stack.append(i)
            else:
                stack.pop()

                if len(stack) == 0:
                    stack.append(i)
                else:
                    length = max(length, i - stack[-1])

        return length


solution = Assisnment()

print(solution.longestValidParentheses("(()"))
print(solution.longestValidParentheses(")()())"))
print(solution.longestValidParentheses(""))
