class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        # Map each character to its last occurring index
        last_occurrence = {char: idx for idx, char in enumerate(s)}
        stack = []
        seen = set()

        for idx, char in enumerate(s):
            # Skip if character is already in the result stack
            if char in seen:
                continue

            # Remove characters that are greater than the current char
            # AND appear again later in the string
            while stack and char < stack[-1] and idx < last_occurrence[stack[-1]]:
                removed_char = stack.pop()
                seen.remove(removed_char)

            stack.append(char)
            seen.add(char)

        return "".join(stack)