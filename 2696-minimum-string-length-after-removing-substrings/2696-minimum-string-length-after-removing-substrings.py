class Solution:
    def minLength(self, s: str) -> int:
        my_stack = []

        for i in s:
            if i == "B" and len(my_stack) > 0:
                top = my_stack[-1]
                if top == "A":
                    my_stack.pop()
                else:
                    my_stack.append(i)
            elif i == "D" and len(my_stack) > 0:
                top = my_stack[-1]
                if top == "C":
                    my_stack.pop()
                else:
                    my_stack.append(i)
            else:
                my_stack.append(i)

        return len(my_stack)