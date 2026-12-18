class Solution:
    def minLength(self, s: str) -> int:
        st = []

        for x in s:
            if x == "B":
                if st and st[-1] == "A":
                    st.pop()
                else:
                    st.append(x)
            elif x == "D":
                if st and st[-1] == "C":
                    st.pop()
                else:
                    st.append(x)
            else:
                st.append(x)
        return len(st)